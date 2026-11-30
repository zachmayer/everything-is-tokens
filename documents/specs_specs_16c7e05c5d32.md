---
url: https://datatracker.ietf.org/doc/draft-liu-iotops-pqc-uasc/00/
published: 2026-11-18T00:50:43+00:00
source: specs
domain: specs
license: IETF-Trust-unmodified
---

# Post-Quantum Cryptographic Protection Profile for OPC UA Secure Conversation

## Abstract

This document specifies an experimental post-quantum cryptographic protection profile for the OPC Unified Architecture Secure Conversation protocol (OPC UA UASC) carried over the opc.tcp transport. The profile uses ML-KEM-768 for SecureChannel key establishment, ML-DSA for asymmetric signatures, HKDF-SHA-256 for key derivation, and AES-256-GCM for symmetric message protection. It defines the profile identifiers, nonce encoding, key schedule, authenticated-encryption inputs, certificate and public-key binding requirements, token rollover behavior, and implementation and interoperability requirements.

The profile is derived from an experimental open62541 implementation and is intended to support interoperability experiments and review in the IOT Operations Working Group. The identifiers and wire behavior in this document are provisional. This document does not assign an official OPC UA SecurityPolicy identifier and does not claim conformance with an OPC Foundation specification.

## 1. Introduction

OPC Unified Architecture (OPC UA) is used in industrial automation and other operational technology environments. OPC UA Secure Conversation (UASC) provides application authentication, message integrity, confidentiality, and SecureChannel token management for transports such as `opc.tcp`. Existing deployments commonly rely on classical public-key algorithms in the application signature and SecureChannel establishment path. A sufficiently capable quantum computer would threaten those algorithms and would also make recorded traffic vulnerable to retrospective decryption when long-term authentication or key-establishment keys are compromised.

This document defines a concrete profile that can be implemented by UASC stacks while the OPC UA ecosystem evaluates post-quantum and hybrid migration options. The profile is deliberately narrow: it describes one ML-KEM parameter set, three ML-DSA parameter-set variants, one HKDF construction, and one AEAD construction. The narrow profile makes byte-level interoperability testing possible and exposes the protocol decisions that require review before standardization.

The profile is an IETF Experimental specification. It describes a protocol mapping for OPC UA, but it does not replace OPC UA Part 4 or Part 6 and does not create a new official OPC UA SecurityPolicy. An implementation claiming support for this document MUST treat the identifiers as provisional until the relevant registries and the OPC UA specification are updated.

## 2. Conventions and Requirements Language

The key words MUST, MUST NOT, REQUIRED, SHALL, SHALL NOT, SHOULD, SHOULD NOT, RECOMMENDED, NOT RECOMMENDED, MAY, and OPTIONAL in this document are to be interpreted as described in [RFC2119] and [RFC8174] when, and only when, they appear in all capitals.

## 3. Scope and Relationship to OPC UA

This document specifies a cryptographic profile for the UASC OpenSecureChannel (OPN), Message (MSG), and CloseSecureChannel (CLO) message paths. It assumes the message framing, sequence headers, SecurityToken fields, endpoint discovery, session services, and application-layer semantics defined by OPC UA Part 4 and Part 6 [OPCUA-Part4][OPCUA-Part6].

The profile does not define a new transport, a new OPC UA service, a new user identity token, or a replacement for the OPC UA certificate profile. In particular, an implementation MUST continue to enforce the OPC UA ApplicationUri and certificate validation rules applicable to its deployment. The profile defines additional requirements for binding an ML-DSA verification key to the authenticated application identity.

Formal allocation of a permanent OPC UA SecurityPolicy URI, inclusion in the OPC UA SecurityPolicy table, and changes to OPC UA conformance requirements are outside the authority of this document and require coordination with the OPC Foundation.

## 4. Threat Model and Design Goals

The adversary is assumed to control or observe the network between UASC peers, inject, delete, replay, delay, reorder, and modify messages, and record traffic for later cryptanalysis. The adversary can submit malformed public keys, ciphertexts, signatures, certificates, and message headers. The adversary is not assumed to have extracted an endpoint's private ML-KEM or ML-DSA key, compromised the certificate trust anchor, or obtained an implementation's protected signing-service authorization token.

The profile has the following goals:

- Provide a post-quantum key-establishment path for the SecureChannel symmetric keys.
- Authenticate OPN messages with a post-quantum signature and bind the signature key to the application certificate and configured peer identity.
- Provide confidentiality and integrity for MSG and CLO traffic with an AEAD construction.
- Preserve UASC SecurityToken rollover, chunking, and sequence-number processing.
- Make algorithm identifiers, byte ordering, key labels, and authenticated data explicit enough for independent implementations.

The profile does not claim protection against endpoint compromise, denial of service, traffic analysis, implementation side channels, weak random-number generators, or a compromised certificate authority. Those risks require deployment and implementation controls in addition to this profile.

## 5. Profile Identification and Algorithm Suites

A peer selects this profile using the SecurityPolicy identifier advertised by the OPC UA endpoint. The following identifiers are provisional names allocated in the private `urn:open62541-pqc` namespace:

| SecurityPolicy identifier | Signature algorithm | Key establishment | Message protection |
|----|----|----|----|
| urn:open62541-pqc:SecurityPolicy#ML-KEM-768-ML-DSA-44-AES-256-GCM | ML-DSA-44 | ML-KEM-768 | AES-256-GCM |
| urn:open62541-pqc:SecurityPolicy#ML-KEM-768-ML-DSA-65-AES-256-GCM | ML-DSA-65 | ML-KEM-768 | AES-256-GCM |
| urn:open62541-pqc:SecurityPolicy#ML-KEM-768-ML-DSA-87-AES-256-GCM | ML-DSA-87 | ML-KEM-768 | AES-256-GCM |

All three variants use the same key-establishment, key-derivation, nonce, and AEAD rules. Only the ML-DSA parameter set and the resulting signature and public-key lengths differ. An endpoint MUST select exactly one variant for a SecureChannel. A peer MUST reject an endpoint that changes the variant after the SecureChannel has been opened.

For this experimental document, the algorithm identifiers used by the reference implementation are:

- `urn:open62541-pqc:ML-DSA-44`, `urn:open62541-pqc:ML-DSA-65`, or `urn:open62541-pqc:ML-DSA-87` for OPN signatures.
- `urn:open62541-pqc:OPN-SignedOnly` for the OPN asymmetric-encryption operation.
- `urn:open62541-pqc:AES-256-GCM-Tag` for the symmetric authentication tag operation.
- `urn:open62541-pqc:AES-256-GCM` for symmetric encryption and decryption.

These identifiers are descriptive profile values, not IANA registrations. A future standards-track version should replace them with identifiers governed by an agreed registry.

## 6. SecureChannel Key Establishment

The profile maps ML-KEM to the two SecureChannel nonces exchanged in the OPN request and response. The client generates an ML-KEM-768 key pair and sends the public key as the client SecureChannel nonce. The server encapsulates to that public key and sends the resulting ciphertext as the server SecureChannel nonce. The peer MUST verify the exact lengths before invoking the KEM operation.

| Value | Encoding | Length |
|----|----|----|
| Client SecureChannel nonce | ML-KEM-768 public key, opaque octets | 1184 octets |
| Server SecureChannel nonce | ML-KEM-768 ciphertext, opaque octets | 1088 octets |
| ML-KEM shared secret | ML-KEM output, kept internal | 32 octets |

For a client-generated public key `PK`, a server computes `(CT, SS) = Encaps(PK)`. The client computes `SS = Decaps(SK, CT)`. A KEM failure, a length mismatch, or a decapsulation failure MUST abort the SecureChannel without exposing a distinguishable oracle to an unauthenticated peer.

The client and server nonce values are also the key-establishment transcript inputs. They MUST be used exactly as received, including all leading or trailing zero octets. Implementations MUST NOT parse, normalize, compress, or concatenate them using a text encoding.

The KEM operation is performed within the OPN exchange already defined by UASC. No additional UASC message type is introduced. A peer that does not understand the profile will not be able to interpret the nonce lengths or profile identifier and MUST fail closed during endpoint or SecureChannel negotiation.

## 7. Key Schedule

The profile derives one client-to-server and one server-to-client key and initialization vector from the ML-KEM shared secret. Let `CN` be the client nonce, `SN` be the server nonce, and `SS` be the 32-octet ML-KEM shared secret.

First compute:

`salt = SHA-256(CN || SN)`

where `||` denotes octet-string concatenation and the client value precedes the server value regardless of which peer performs the computation. Then, for each direction, apply HKDF-SHA-256 [RFC5869] with:

- HKDF-Extract salt: `salt`.
- HKDF-Extract input keying material: `SS`.
- HKDF-Expand info for client-to-server: the ASCII octets of `open62541-private-PQC-UASC-v1/c2s`.
- HKDF-Expand info for server-to-client: the ASCII octets of `open62541-private-PQC-UASC-v1/s2c`.
- HKDF-Expand length: 44 octets.

For a direction-specific output `OKM`, the first 32 octets are the AES-256-GCM key and the final 12 octets are the base initialization vector:

`key = OKM[0..31]`

`base-iv = OKM[32..43]`

The client uses the `c2s` material for locally generated MSG and CLO chunks and the `s2c` material for received chunks. The server uses the inverse mapping. Direction labels are part of the transcript domain separation and MUST be compared as exact ASCII octets.

The HKDF label above is retained from the reference implementation and is provisional. A future revision MUST either retain it for compatibility or define an explicit version negotiation and migration rule.

## 8. OPN Signature Processing

OPN messages use the UASC asymmetric signing input defined by OPC UA Part 6. The profile replaces the classical signature algorithm with the selected ML-DSA parameter set. The signer and verifier MUST use the exact serialized UASC signing input, without adding a profile-specific text prefix or changing the OPC UA byte order.

The reference profile advertises OPN as signed-only. The asymmetric-encryption operation is therefore a no-op for the OPN payload, while the ML-DSA signature authenticates the OPN signing input. OPN confidentiality is not provided by this profile; confidentiality begins with the symmetric MSG and CLO path after the SecureChannel keys have been derived. Implementations and user interfaces MUST NOT describe this signed-only OPN behavior as full OPN encryption.

The ML-DSA public key used for verification MUST be bound to the authenticated application identity. At minimum, the verifier MUST check:

- the peer certificate chain and validity period according to the deployment trust policy;
- the OPC UA ApplicationUri and certificate URI SAN binding;
- the configured ML-DSA public-key binding for the peer; and
- the selected ML-DSA parameter set and exact public-key length.

A successful X.509 path check alone MUST NOT authorize an unrelated ML-DSA public key. Conversely, a matching ML-DSA key pin MUST NOT replace certificate validity, application identity, or authorization checks.

## 9. MSG and CLO Authenticated Encryption

MSG and CLO chunks use AES-256-GCM [RFC5116] with a 32-octet direction key, a 12-octet nonce, a 16-octet authentication tag, and no padding introduced by this profile. The UASC message and symmetric security headers are left in cleartext as required for routing and token selection. The sequence header and payload are included in the encrypted portion.

The additional authenticated data (AAD) is the exact serialized channel header followed by the exact serialized symmetric security header of the chunk. In the reference UASC mapping this is the message-type/chunk-type/message-size header followed by the four-octet SecurityToken identifier. The AAD is not reconstructed from parsed fields; it is taken from the received or transmitted octets so that alternate encodings cannot be accepted.

Let `IV` be the direction-specific base IV, `T` be the four-octet SecurityToken identifier interpreted as an unsigned 32-bit little-endian value, and `S` be the 32-bit sequence counter selected by the UASC mapping for the chunk. The profile constructs the 12-octet GCM nonce as follows:

`N[0..11] = IV`

`N[0..3] = N[0..3] XOR LE32(T)`

`N[4..7] = N[4..7] XOR LE32(S)`

`N[8..11]` remains unchanged.

Here `LE32` is the four-octet little-endian encoding and XOR is bytewise. The sequence counter is not a new on-wire field; it is the UASC SequenceNumber associated with the chunk, mapped to the profile callback's previous-sequence convention. The sender and receiver MUST use the same effective counter for a given chunk. In the reference open62541 integration, the sender callback receives the previous sequence value and the receiver normalizes its receive counter by one before applying the masking operation. An independent implementation MUST test this mapping against the wire SequenceHeader and MUST reject an ambiguous counter mapping.

The ciphertext and tag are serialized as the ciphertext followed immediately by the 16-octet GCM tag. A receiver MUST verify the tag before releasing any decrypted octets to the UASC message decoder or application. Authentication failure, an invalid token, an invalid sequence transition, or a nonce reuse condition MUST terminate the affected SecureChannel.

## 10. Sequence Numbers, Replay, and SecurityToken Rollover

The profile relies on UASC sequence-number processing and does not add a second replay counter. A receiver MUST enforce the sequence-number and chunk-order rules of OPC UA Part 6 before accepting an authenticated message. The receiver MUST reject a duplicate protected chunk, a stale chunk outside the permitted rollover window, and a chunk that cannot be associated with an active or valid previous SecurityToken.

During SecurityToken rollover, a peer MAY receive a message protected under the previous token while the new token is already locally installed, as permitted by UASC. The receiver MUST select the SecurityToken identifier from the chunk's cleartext symmetric security header when selecting the direction key and computing the nonce. It MUST NOT blindly use only the newest locally stored token.

Token identifiers and sequence numbers are finite fields. An implementation MUST ensure that the same direction key and base IV are never used with a repeated effective nonce. Before exhaustion or wraparound of the sequence space, the implementation MUST establish a new SecureChannel and fresh ML-KEM shared secret. A SecurityToken rollover alone is insufficient if it can reuse the same key, IV, token identifier, and sequence tuple.

Chunking does not change the AEAD construction. Each chunk is independently authenticated with its own AAD and effective sequence counter. The UASC message reassembly layer MUST deliver a complete message only after every chunk has passed authentication and sequence validation.

## 11. Certificates and Key Binding

Deployments MUST use certificates and trust processing compatible with OPC UA Part 6 and the applicable X.509 profile [RFC5280]. The certificate's ApplicationUri and key usage constraints remain authoritative for OPC UA application identity.

This profile adds an ML-DSA binding. The binding MAY be represented by a standardized certificate extension, a profile-defined certificate extension, or a separately provisioned authenticated pin. Until a certificate extension is standardized, an implementation using an out-of-band pin MUST record the hash or exact octets of the expected ML-DSA public key and MUST fail closed when the peer key does not match.

The reference implementation supports X.509 DER certificates together with an independent ML-DSA public-key pin. It can also query an external PKI service for certificate status and signing operations. Such a service is an implementation deployment detail and is not a protocol message or a requirement of this document. A failed, unavailable, malformed, expired, revoked, or unauthorized PKI response MUST be treated as a failed authentication decision.

Private keys, signing-service credentials, and certificate-status tokens MUST be protected as operational secrets. Logging MUST NOT disclose private keys, KEM secret keys, shared secrets, bearer tokens, or complete unredacted certificates when those values are not required for diagnosis.

## 12. Negotiation, Downgrade, and Failure Handling

A client MUST verify that the selected endpoint advertises the requested provisional SecurityPolicy identifier and the required SignAndEncrypt security mode before opening a SecureChannel. A server MUST reject an OPN request whose profile identifier, nonce length, ML-DSA algorithm, or key length is inconsistent with the configured endpoint.

An implementation supporting both classical and post-quantum policies MUST apply an explicit local policy for algorithm selection. It MUST NOT silently fall back from this profile to a classical policy after a cryptographic failure, an unsupported nonce length, a signature failure, or a certificate-binding failure. Any fallback, if permitted by deployment policy, MUST require a separate endpoint selection or an explicit authenticated configuration decision.

Malformed, truncated, overlong, or unexpected nonce fields MUST cause the OPN exchange to fail. KEM, ML-DSA, HKDF, AES-GCM, certificate, and token-processing errors MUST be reported as a generic secure-channel failure to an unauthenticated peer. Detailed diagnostics MAY be logged locally but MUST be access controlled and MUST avoid secret material.

## 13. Implementation Requirements

An implementation claiming support for this profile:

1.  MUST implement exact ML-KEM-768 public-key, ciphertext, and shared-secret lengths.
2.  MUST implement at least one of the three ML-DSA variants and MUST reject parameter-set mismatches.
3.  MUST implement the byte-exact nonce, AAD, HKDF, and AES-GCM rules in this document.
4.  MUST use a cryptographically secure random generator for ML-KEM key generation and other profile nonces.
5.  MUST perform constant-time or library-provided verification operations where required by the selected cryptographic library.
6.  MUST provide negative tests for modified ciphertext, modified tag, duplicate sequence number, wrong token, wrong certificate, wrong ML-DSA key, wrong parameter set, and malformed KEM values.
7.  SHOULD provide independent interoperability evidence with at least one implementation not sharing the same cryptographic and UASC callback code.

Implementations SHOULD use the approved algorithm implementations and parameter definitions in NIST FIPS 203 and FIPS 204 [FIPS203][FIPS204]. An implementation MUST document its library version, algorithm provider, random-number source, certificate binding method, and any hardware signing boundary.

## 14. Interoperability and Test Vectors

A future standards-track revision needs canonical test vectors containing at least: ML-KEM key pairs, client and server nonce values, the shared secret, the SHA-256 salt, both HKDF outputs, both base IVs, token and sequence values, AAD, plaintext, ciphertext, and authentication tag. Test vectors MUST include all three ML-DSA parameter-set variants or explicitly define a subset for conformance.

The reference implementation is based on open62541 version 1.5.9 with a private UASC extension and liboqs version 0.16.0. Its current test suite exercises OPN, CreateSession, ActivateSession, Read, Write, token renewal, large multi-chunk messages, concurrent clients, ciphertext tampering, duplicate protected messages, certificate pin mismatch, ML-DSA pin mismatch, and fail-closed PKI status handling.

The current evidence is a same-stack loopback validation. It does not yet demonstrate cross-vendor interoperability, a second independent UASC implementation, long-duration sequence exhaustion behavior, all OPC UA services, all network-loss and reordering cases, or a complete formal replay-security argument. Those gaps are work items for subsequent revisions.

## 15. IANA Considerations

This document makes no request of IANA. The provisional URNs and algorithm identifiers in this document are private experimental values and are not registered by this document. A future standards-track document that defines permanent identifiers should specify the relevant IANA or OPC UA registry actions and the designated expert or review policy.

## 16. Security Considerations

This document defines a post-quantum cryptographic profile, but the security of a deployment depends on the complete UASC implementation and its operational environment. ML-KEM-768 and ML-DSA are assumed to provide the security properties documented by their standard specifications. This document does not make an independent security claim about those algorithms or about any particular cryptographic library.

The profile currently uses pure ML-KEM and ML-DSA. It does not combine a classical key-establishment secret with the ML-KEM secret. Deployments that require protection if either a classical or post-quantum assumption fails need a separately specified hybrid construction; they MUST NOT infer hybrid security from this profile.

OPN is signed-only in the reference profile. OPN metadata and the OPN payload are therefore not confidential. An observer can learn the existence, timing, and size of the OPN exchange. Deployments requiring OPN confidentiality need a separately reviewed profile that defines and tests an asymmetric encryption or hybrid protection operation.

AES-GCM security depends on nonce uniqueness under each key. The token and sequence masking rules are intended to prevent nonce reuse across protected chunks, but an implementation bug in sequence handling, token rollover, concurrent send paths, or counter wraparound can invalidate this property. Implementations MUST serialize or otherwise coordinate counter allocation, MUST test rollover and restart behavior, and MUST establish fresh keys before counter exhaustion.

Certificate trust, ML-DSA key binding, and downgrade protection are part of the authenticated security boundary. Accepting a valid X.509 certificate with an unrelated ML-DSA key, accepting a key solely because it is pinned, or silently selecting a weaker classical policy can defeat the intended authentication or post-quantum property.

External signing and certificate-status services create availability and authorization dependencies. A service request made synchronously from a UASC cryptographic callback can block a protocol thread and can create denial-of-service pressure. Deployments SHOULD isolate such services, bound request time, protect authorization tokens, and fail closed. The service endpoint itself MUST be authenticated and authorized according to local policy.

Industrial control systems have safety and availability requirements that are not addressed by this profile. Operators SHOULD test failure behavior, certificate renewal, key rollover, endpoint recovery, and resource exhaustion in an isolated environment before enabling the profile on a production control network.

## Implementation Status

This section records the status of the reference implementation as of this Internet-Draft version. It is provided for community review and is not a conformance statement.

| Item | Status |
|----|----|
| UASC transport | open62541 v1.5.9 private fork; opc.tcp loopback tested |
| Key establishment | ML-KEM-768; client public key and server ciphertext carried in UASC nonces |
| Signatures | ML-DSA-44, ML-DSA-65, and ML-DSA-87 supported |
| Symmetric protection | HKDF-SHA-256 and AES-256-GCM for MSG/CLO |
| Certificate binding | X.509 plus independent ML-DSA public-key pin; optional external PKI status/signing service |
| Interoperability | No independent third-party implementation reported for this version |
| Test vectors | Not yet published as canonical vectors |

Implementation-specific source, build, and test information is maintained with the open62541 PQC integration. The implementation status may change independently of this document and should be rechecked for each revision.
