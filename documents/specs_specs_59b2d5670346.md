---
url: https://datatracker.ietf.org/doc/draft-liu-iotops-pqc-wireguard/00/
published: 2026-11-18T07:47:39+00:00
source: specs
domain: specs
license: IETF-Trust-unmodified
---

# An Experimental Post-Quantum Bootstrap Profile for WireGuard

## Abstract

This document specifies an experimental post-quantum bootstrap profile for WireGuard. A mutually authenticated ML-KEM-768 and ML-DSA exchange derives a 32-octet preshared key (PSK), verifies key possession, and binds it to configured endpoint identities and WireGuard public keys. The resulting key is installed through the ordinary WireGuard PresharedKey configuration field.

The profile defines canonical binary control records carried over mutually authenticated TLS 1.3 on TCP, with explicit message lengths, freshness, state transitions, and failure processing. Bootstrap carries the post-quantum contribution into the WireGuard PSK input; it is therefore part of the post-quantum provisioning mechanism. The native WireGuard Noise handshake and transport packet format are unchanged.

## 1. Introduction

WireGuard uses the NoiseIKpsk2_25519_ChaChaPoly_BLAKE2s handshake with an optional 32-octet preshared key [WIREGUARD] [NOISE]. This document uses ML-KEM-768 and ML-DSA to establish and authenticate that PSK before the native handshake.

The bootstrap has a direct post-quantum role: ML-KEM contributes a secret to the PSK and ML-DSA authenticates the provisioning transcript. The carrier itself is not a post-quantum algorithm. TLS 1.3 provides a standard transport security layer for the control exchange; the post-quantum properties described here depend on the inner KEM and signatures rather than on an assumption that ordinary TLS certificates or key exchange are post-quantum.

This experimental draft defines the bootstrap record format and its TLS/TCP binding. It assigns no native WireGuard packet type, TCP port, or registered ALPN identifier. The record format and application protocol label are draft-specific experimental values.

## 2. Conventions and Requirements Language

The key words MUST, MUST NOT, REQUIRED, SHALL, SHALL NOT, SHOULD, SHOULD NOT, RECOMMENDED, NOT RECOMMENDED, MAY, and OPTIONAL in this document are to be interpreted as described in BCP 14 [RFC2119] and [RFC8174] when, and only when, they appear in all capitals.

In this document, the WireGuard endpoint that initiates provisioning is the `Client` and the other endpoint is the `Server`. The octet-string operator `||` denotes concatenation. The native WireGuard protocol terms and fields retain the meanings defined by the WireGuard protocol and configuration format.

## 3. Scope and Relationship to WireGuard

The external control plane establishes a PSK bound to a configured pair of WireGuard static public keys, two expected ML-DSA identities, a tunnel name, a suite, and a fresh transaction. Both endpoints MUST obtain the WireGuard public keys from their authorized interface configuration and check peer-key bindings before installing the PSK.

The reference project supports hierarchical, identity-indexed, and hybrid ML-DSA PKI services through signing and verification callbacks. A callback MUST verify the configured peer identity, role, current credential validity and authorization. A record does not introduce a new trust anchor or authorize a different identity. The carrier is separate from the native WireGuard UDP endpoint.

## 4. Threat Model and Goals

An adversary may observe, inject, modify, delay, reorder, and replay bootstrap traffic and may submit malformed keys, signatures, lengths, or confirmation values. The profile aims to provide authenticated post-quantum PSK establishment bound to authorized endpoint identities and WireGuard keys, with fresh sessions and explicit key confirmation.

A compromised endpoint, signing key, KEM key, trust anchor, PKI service, or WireGuard private key remains outside the threat model. The profile relies on local authorization and secure configuration installation and does not guarantee availability or prevent traffic analysis.

## 5. Algorithm Suite and Parameters

The experimental profile identifier is wireguard-pq-bootstrap-v2. It identifies the encoded exchange below and is not a native WireGuard or IANA allocation. The earlier logical-only v1 transcript is not accepted by this version.

| Function | Algorithm or value | Length |
|----|----|----|
| Endpoint signature | ML-DSA-44, ML-DSA-65, or ML-DSA-87 | Parameter-set dependent |
| Key encapsulation | ML-KEM-768 | Public key 1184; ciphertext 1088; secret 32 |
| Key derivation | HKDF-SHA-256 | 32-octet output |
| Native tunnel PSK | WireGuard PresharedKey | 32 octets, Base64 in configuration |
| Native tunnel | NoiseIKpsk2_25519_ChaChaPoly_BLAKE2s | WireGuard-defined |

ML-KEM-768 and ML-DSA parameter definitions follow FIPS 203 and FIPS 204 [FIPS203] [FIPS204]. Both endpoints MUST use the same configured ML-DSA parameter set and MUST reject a mismatch. The profile does not negotiate the parameter set in the native WireGuard handshake.

## 6. Identity and Key Binding

Each endpoint MUST have an active ML-DSA identity and a trust path or equivalent authenticated binding. The verifier MUST bind the identity to the expected role and to the WireGuard static public key carried in the bootstrap transcript. A valid signature under an unexpected identity or for a different WireGuard key MUST be rejected.

The profile uses the context string `wireguard-pq-bootstrap-v2` for PKI signing operations. The PKI provider MAY be local or remote, but private signing keys and authorization tokens MUST be protected. A remote signing or status failure MUST cause provisioning to fail closed.

## 7. Bootstrap Exchange

Each transaction uses a new TLS connection and the ordered records ClientInit, ServerHello, ClientProof, ServerFinished, and ClientAck. Each endpoint checks the configured suite, peer identity, role, WireGuard public keys, and tunnel name. The Client generates a fresh 32-octet nonce CN. The Server generates a fresh 32-octet SID and ML-KEM-768 pair (PK_S, SK_S).

1.  ClientInit contains CN, the tunnel name, W_C, W_S, client identity, and server identity. The Server compares the complete binding to authorized local configuration.
2.  ServerHello contains SHA-256(I), SID, PK_S, and the Server's ML-DSA signature on H. Here I is the complete encoded ClientInit, including its 12-octet header. The Client MUST check SHA-256(I), validate the expected Server identity and signature, and reject a stale or substituted reply before encapsulation.
3.  The Client computes (CT, SS_C) = Encaps(PK_S) and signs P. ClientProof contains SID, CT, and that signature. The Server checks SID, verifies the expected Client identity and signature, then computes SS_S = Decaps(SK_S, CT).
4.  Both endpoints derive PSK and separate confirmation keys. ServerFinished contains SID and a 32-octet Server confirmation MAC. The Client validates it before returning a result or enabling PSK installation.
5.  ClientAck contains SID and a 32-octet Client confirmation MAC. The Server validates it before returning a result or enabling PSK installation. No transaction record is accepted twice.

```pseudocode
D = ASCII("WireGuard-PQ-PSK-v2") || 0x00
H = D || ASCII("SERVER") || 0x00 || SHA-256(I) || SID || PK_S
P = D || ASCII("CLIENT") || 0x00 || SHA-256(H) || CT
X = SHA-256(I || encoded-ServerHello || encoded-ClientProof)
server-MAC = HMAC-SHA-256(K_SF, D || ASCII("SERVER") || X)
client-MAC = HMAC-SHA-256(K_CF, D || ASCII("CLIENT") || X)
```

ML-DSA uses context `wireguard-pq-bootstrap-v2`. All concatenations and ASCII labels are exact; the zero octets above are part of the inputs. The ClientInit hash binds both identities, both WireGuard keys, the suite in its header, tunnel name, and fresh Client nonce into both signatures and the key schedule.

## 8. Canonical Records over TLS 1.3 and TCP

The control connection MUST use TCP [RFC9293] with TLS 1.3 [RFC8446]. Both endpoints MUST validate the peer TLS certificate and its authorization for the configured control service. The Client MUST verify the expected server name. The inner ML-DSA identity checks are additionally required. TLS 1.2 and earlier, plaintext, TLS early data (0-RTT), and application records before handshake completion MUST be rejected. No PSK, shared secret, signing key, or KEM private key is transmitted in an application record.

The experimental ALPN value is the ASCII string `wgpq/2`, selected using [RFC7301]. Failure to select this value aborts the connection. This document makes no ALPN registration request; the value is restricted to explicitly configured experiments and requires assignment review before wider use. The TCP port is explicitly configured independently of the WireGuard UDP port; no default or service-port allocation is specified.

```pseudocode
Record = ASCII("WGPQ") || version(1) || type(1) || suite(1) ||
         flags(1) || BE32(body_length) || Body
version = 2
flags = 0
suite = 44 / 65 / 87  (decimal)
```

The fixed header is 12 octets. Body length is between 1 and 8192 inclusive and excludes the header. All multi-octet integers in this carrier are unsigned big-endian. Suite values identify ML-DSA-44, -65, or -87 with signature lengths Lsig of 2420, 3309, or 4627 octets. The suite MUST match configured trust policy; there is no algorithm negotiation. Unknown versions, message types, suite values, or flags terminate the exchange.

| Type | Body fields, in order | Body length |
|----|----|----|
| 1 ClientInit | CN(32); name-length(1); tunnel; W_C(32); W_S(32); client-id-length(2); client-id; server-id-length(2); server-id | 101 + name length + identity lengths |
| 2 ServerHello | SHA-256(I)(32); SID(32); PK_S(1184); signature | 1248 + Lsig |
| 3 ClientProof | SID(32); CT(1088); signature | 1120 + Lsig |
| 4 ServerFinished | SID(32); server-MAC(32) | 64 |
| 5 ClientAck | SID(32); client-MAC(32) | 64 |

Tunnel names contain 1 to 32 ASCII characters from A-Z, a-z, 0-9, dot, underscore, and hyphen. Each identity contains 1 to 255 UTF-8 octets, has no ASCII control characters or DEL, and is compared byte-for-byte to configured identity text without Unicode normalization. The two identities MUST differ. Each WireGuard public key is exactly 32 octets and MUST match the authorized configured key; an all-zero key is rejected. The ClientInit fields have no separators or terminators beyond the specified lengths.

TLS records and TCP reads need not align to bootstrap records. A receiver first reads exactly 12 header octets, validates the type, suite, flags, and length before allocating the body, then reads exactly body_length octets and rejects any internal length mismatch or surplus field. It processes exactly the five ordered messages of one transaction and closes the connection after completion or failure. TLS resumption MUST NOT reuse a bootstrap SID, KEM key pair, or pending state.

The complete transaction and any pending key material MUST expire within 30 seconds. The caller of the reference stream API owns connection establishment, a finite read/write deadline, and connection closure; the state machine additionally checks elapsed transaction age before accepting each response. Resource policy MUST bound concurrent connections. Cryptographic failure causes connection termination with a generic local error category; detailed credential or KEM failure causes MUST NOT be exposed to an unauthenticated application peer.

## 9. PSK Derivation and Provisioning

After the authenticated KEM exchange, derive three independent 32-octet values using HKDF-SHA-256 [RFC5869]. SS is the local KEM shared secret. H is the exact Server signature input above.

```pseudocode
salt = SHA-256(D || SID || CT)
T = SHA-256(H || CT)
PRK = HKDF-Extract(salt, SS)
PSK = HKDF-Expand(PRK, D || T, 32)
K_SF = HKDF-Expand(PRK,
    D || ASCII("SERVER-FINISHED") || 0x00 || T, 32)
K_CF = HKDF-Expand(PRK,
    D || ASCII("CLIENT-FINISHED") || 0x00 || T, 32)
```

D includes its terminating zero octet in every formula, including the PSK info. Confirmation keys are not used as WireGuard keys. The PSK is returned only after the corresponding peer confirmation succeeds. Invalid KEM ciphertexts can cause implicit rejection and an unrelated secret; a confirmation-MAC mismatch MUST abort provisioning.

Install the resulting 32-octet PSK in the configured peer's PresharedKey field using standard Base64. Interface private keys remain local. Both WireGuard public keys MUST match those in the signed ClientInit binding. Configuration updates MUST be authorized and atomic within each endpoint. The carrier does not provide a distributed atomic configuration commit; loss during completion requires recovery through a fresh bootstrap and explicit status reconciliation before declaring the tunnel ready.

The reference carrier returns a key and authenticated binding to the caller; the caller owns protected persistent storage and installation. It MUST NOT log the raw PSK or return it from an unauthenticated diagnostic API. The existing local project demonstrator also creates example configurations; those secret-bearing results require the same access restrictions.

## 10. Native WireGuard Handshake and Data Plane

Once the PSK is provisioned, the endpoints run the native WireGuard handshake. The profile does not add an ML-KEM field to the initiation or response packets and does not change the Noise construction. The native protocol combines its usual Curve25519 handshake state with the configured PSK according to NoiseIKpsk2 and then protects transport packets with WireGuard's standard ChaCha20-Poly1305 construction.

The PSK MUST be installed before the first handshake that is intended to use this profile. A configuration that omits the PSK, uses a different PSK, or associates it with the wrong peer MUST be treated as a provisioning failure. Native WireGuard rekey and cookie behavior remain applicable.

The implementation validates the generated configuration through both an offline ChaCha20-Poly1305 check with tamper rejection and a native WireGuard runtime test. The runtime test has passed with wireguard-go and wireguard-tools in isolated Linux network namespaces: both peers complete the native NoiseIKpsk2 handshake using the ML-KEM-derived PSK, and a UDP payload is sent through the tunnel and returned unchanged. The test procedure and acceptance checks are described in Section 13.1.

## 11. Freshness, Replay, and Rotation

Each transaction requires a fresh CN, SID, and ML-KEM pair. The Client accepts only a ServerHello tied to its current encoded ClientInit. The Server accepts only one ClientProof and ClientAck for its current SID. The one-use state machine, signed Client nonce, two confirmation MACs, and 30-second lifetime prevent reuse of completed records as a new provisioning result. A retry creates a new transaction; a record MUST NOT reset or reopen completed state.

PSK rotation SHOULD occur before operational limits, after a credential change, or after suspected compromise. Installation is atomic per endpoint; a coordinated recovery procedure is required if the other endpoint has not completed installation. Superseded PSKs and KEM private keys MUST be removed from protected stores. Implementations SHOULD minimize secret lifetime and avoid retaining complete secret-bearing configurations.

## 12. Failure Handling and Downgrade Protection

Invalid signatures, identity bindings, ML-KEM lengths, ciphertexts, transcript hashes, parameter sets, or configuration key relationships MUST abort provisioning. An implementation supporting a classical provisioning path MUST NOT silently choose that path after a post-quantum failure. Any fallback MUST be an explicit, authenticated local policy decision.

Detailed error diagnostics MAY be logged locally, but unauthenticated control-plane responses SHOULD NOT distinguish signature, KEM, authorization, and transcript failures. Logs MUST NOT contain private keys, ML-KEM secret keys, shared secrets, PSKs, bearer tokens, or complete secret-bearing configurations.

## 13. Implementation Requirements and Status

The implementation provides canonical binary record codecs, a five-message state machine, ML-DSA callbacks into the project's existing PKI services, ML-KEM-768, HKDF-SHA-256, confirmation MACs, and a TLS 1.3 stream adapter. The local demonstrator now serializes each logical record and validates the parsed fields before producing WireGuard configurations. A separate bootstrap_over_tls service method runs the same exchange on an established mutually authenticated TLS connection.

Tests execute all three ML-DSA suites, actual KEM and signature operations, malformed and altered records, Client nonce and identity-binding checks, stale records, one-use state, failed confirmation, and an actual OpenSSL TLS 1.3 exchange with certificate checks and ALPN. The TLS test uses memory BIOs carrying fragmented encrypted bytes and does not require listening sockets. The fixture certificate is local test material. Published regression vectors cover encoded records, transcripts, KDF outputs, and confirmations; they are not NIST validation vectors.

The bootstrap stream API returns the PSK and authenticated binding to its caller. The runtime test harness installs the generated configuration in temporary WireGuard interfaces for validation. Operators MUST document the PKI parameter set, certificate checks, endpoint authorization, stream deadlines, PSK storage and installation procedure, and native WireGuard version. Python does not guarantee physical zeroization of released byte strings.

### 13.1. Native Handshake and Tunnel UDP Validation

On 18 November 2026, the reference implementation's native runtime regression test passed using a hierarchical PKI with ML-DSA-65, ML-KEM-768, wireguard-go userspace TUN interfaces, and wireguard-tools. The test first completes the local binary bootstrap exchange and generates two peer configurations containing the resulting PSK and the bound WireGuard public keys. It then invokes the runtime harness with those configurations.

1.  The harness creates separate Client and Server network namespaces, connects them with a dedicated veth pair, starts one wireguard-go instance per namespace, and installs the generated interface and peer keys. Tunnel addresses and routes carry the test UDP traffic through the WireGuard interfaces.
2.  The Client sends a UDP test payload to an echo service at the Server's tunnel address. The test accepts the round trip only when the received payload matches the transmitted payload byte-for-byte.
3.  The harness queries wireguard-tools and requires a nonzero latest-handshake timestamp at both peers and positive transmit and receive counters at both peers. All payload, handshake, and counter checks must succeed for the test to pass.
4.  After the test, the harness removes the temporary interfaces, namespaces, wireguard-go processes, and configuration files.

The regression test is `test_real_wireguard_go_tunnel_round_trip` in `tests/test_wireguard_pqc_service.py`; it invokes `run_tunnel_test` and `backend/wireguard_tunnel_test_worker.py`. This execution validates the local bootstrap-derived PSK, native handshake, and tunnel UDP data path. The TLS bootstrap carrier is exercised by the separate TLS test described above.

## 14. IANA Considerations

This document makes no request of IANA. The profile names, message types, and experimental ALPN value are configured local values. No TCP service port or native WireGuard identifier is assigned. Any later public registration of the ALPN value requires the applicable IANA procedure.

## 15. Security Considerations

The post-quantum contribution depends on ML-KEM-768, ML-DSA, fresh randomness, key confidentiality, and authorized identity bindings. Ordinary TLS certificates or TLS key exchange MUST NOT be described as post-quantum merely because this carrier uses them. The signed inner exchange and confirmation keys authenticate and confirm the post-quantum provisioning material.

All record headers and lengths are checked before expensive processing. The signed ClientInit hash prevents substitution of endpoint identities, WireGuard keys, suite, tunnel, or Client nonce. Fresh SID and KEM state, one-use transitions, finite deadlines, and confirmation MACs prevent stale records or a different KEM secret from producing an accepted PSK. Credential failures and post-quantum failures MUST NOT trigger a silent classical fallback.

The native WireGuard handshake combines its existing Curve25519 state with the PSK according to NoiseIKpsk2. This draft does not provide a new hybrid security proof or alter the native anti-replay, cookie, rekey, and transport mechanisms. Endpoint compromise, leakage of secret-bearing configurations, traffic analysis, and denial of service remain outside the cryptographic guarantees of the bootstrap.

## A. Reference Code and Regression Vectors

The accompanying source package provides pqc_profiles/wireguard.py, the project service adapter, and tests/test_pqc_wire_profiles.py. The public fixture tests/vectors/pqc_wire_profiles.json contains complete hexadecimal records and cryptographic inputs and outputs. Private keys and secrets in that fixture are disposable public test material and MUST NOT be used for an operational session.

Tests use actual post-quantum operations and verify HKDF outputs independently using the RFC 5869 extract and expand formulas. The local vector generator can create a new fixture; its random ML-KEM input means regeneration intentionally changes the recorded bytes. The archived fixture is the fixed regression input.
