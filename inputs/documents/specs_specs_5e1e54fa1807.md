---
url: https://datatracker.ietf.org/doc/draft-arends-dnsop-ds-link/00/
published: 2026-11-28T21:39:45+00:00
source: specs
domain: specs
license: IETF-Trust-unmodified
---

# DNSSEC Delegation Signer Link

## Abstract

This document defines DS-LINK, a mechanism for authenticating a delegated zone’s DNSKEY RRset using DNSKEY digests published at a separate DNS name. This allows the delegated zone to roll its key-signing key (KSK) without updating the reference in the delegating zone. A DS RR with a special Digest Type or a DELEG RR with a ds-link key identifies the DS-LINK RRset. The validator independently authenticates that RRset and uses a matching DNSKEY to validate an RRSIG covering the delegated zone’s DNSKEY RRset.

## 1. Introduction

With conventional Delegation Signer (DS) records, replacing a key-signing key (KSK) referenced by a DS record requires an update in the delegating zone. DS-LINK allows the delegated zone operator to roll its KSK by updating the key digests in a DS-LINK RRset while the reference in the delegating zone stays unchanged.

A DS Pointer RR uses the DS-LINK Digest Type to carry the owner name of a DS-LINK RRset in its Digest field. A DELEG RR can carry the same name in its ds-link key. The validator authenticates the DS or DELEG RRset carrying the reference and independently authenticates the referenced DS-LINK RRset. It then uses a DNSKEY that matches a published digest to validate an RRSIG covering the delegated zone's apex DNSKEY RRset.

Each DS-LINK key digest is computed over the DNSKEY RDATA alone. The authenticated reference binds the delegation to the DS-LINK RRset, allowing multiple delegations that use the same DNSKEYs to share that RRset.

## 2. Conventions and Terminology

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", and "MAY" in this document are to be interpreted as described in BCP 14 ([RFC2119] and [RFC8174]) when, and only when, they appear in all capitals, as shown here.

- DS Pointer RR: a DS RR at a delegation point whose Digest Type is the DS-LINK Digest Type.
- Target name: The Fully Qualified Domain Name (FQDN) carried in a DS Pointer RR’s Digest field or a DELEG RR’s ds-link value.
- DS-LINK RRset: A set of DS-LINK RRs at the target name containing digests of DNSKEY RRs at the apex of the delegated zone.
- Key digest: a digest calculated over the canonical RDATA of one DNSKEY RR.
- Authentication path: A candidate route to authenticating the delegated zone’s apex DNSKEY RRset using a conventional DS RR, a DS Pointer RR, or a ds-link value in a DELEG RR. A successful path extends the DNSSEC chain of trust to that RRset.

## 3. The DS-LINK Digest Type

The DS-LINK Digest Type is a special value in the DNSSEC Delegation Signer (DS) Resource Record (RR) Type Digest Algorithms registry. The value used in this document is TBD by IANA.

For a DS RR using the DS-LINK Digest Type:

- The Key Tag field MUST be zero.
- The Algorithm field MUST contain the DS-LINK indicator value assigned from the DNS Security Algorithm Numbers registry. This value is a marker and does not identify a DNSKEY algorithm. It MUST NOT be used in a DNSKEY or RRSIG RR, or in a DS RR whose Digest Type is not the DS-LINK Digest Type.
- The Digest field MUST contain the target name, encoded as specified below.

The target name in the Digest field MUST be encoded in uncompressed DNS wire format and in canonical form, with ASCII letters in lowercase. The name MUST consume the entire Digest field. Trailing octets are not permitted. Compression pointers MUST NOT be used.

In the presentation format of a DS Pointer RR, the Digest field MUST be represented as a fully qualified domain name, not as hexadecimal digits. The name MUST use the DNS master-file format specified in Section 5.1 of [RFC1035]. It MUST be in canonical form, with ASCII letters in lowercase, and MUST end with a dot. When encoded in the DS RDATA, the name MUST use the uncompressed wire format specified above.

The DS-LINK Digest Type does not identify a cryptographic digest algorithm. Validators MUST interpret the Digest field as a domain name only when the Digest Type is recognized as the DS-LINK Digest Type. A DS RR with any other Digest Type retains the meaning defined by the DNSSEC specifications.

A DS RRset MAY contain conventional DS RRs, DS Pointer RRs, or both. Each record provides an independent authentication path, as described in Section 6.

## 4. The ds-link Delegation Information key

This section defines the `ds-link` Delegation Information key for use in DELEG records as specified in Section 3 of [I-D.ietf-deleg]. The key identifies a DS-LINK RRset that contains digests of DNSKEYs for the delegated zone.

The presentation name of the key is `ds-link`. The value of the ds-link key is the target name. For example:

```text
test.example. DELEG ( mandatory=ds-link
                      server-name=ns1.provider.net.
                      ds-link=key.example.com. )
```

The ds-link key is metadata and does not add name server addresses to the resolver’s SLIST. It MAY appear in a DELEG RR alongside one set of server information keys. A DELEG RR MAY omit the ds-link key, and different DELEG RRs in the same RRset MAY specify different ds-link values. Omission of the key from one DELEG RR does not negate values in other DELEG RRs. Each ds-link value identifies an independent DS-LINK authentication path for the delegated zone and is processed as specified in Section 6.

The ds-link value is encoded as one uncompressed DNS name in wire format. The target name is subject to the requirements in Section 6.

An operator that wants a DELEG RR to be used only by resolvers that support the ds-link key SHOULD list ds-link in that RR’s mandatory key.

## 5. DS-LINK Resource Record

The DS-LINK RR type is TBD by IANA. A DS-LINK RRset is published at the owner name referenced by a DS Pointer RR. It contains digests of individual DNSKEY RRs.

### 5.1. Wire Format

The DS-LINK RDATA wire format is the same as the RDATA wire format of a DS record, as specified in Section 5.1 of [RFC4034].

Each DS-LINK RR contains a digest of one DNSKEY RR. The Key Tag and DNSKEY Algorithm fields MUST match the Key Tag calculated from the DNSKEY RDATA and the Algorithm field in that DNSKEY RDATA. The Key Tag is an identifier and MUST NOT be used as cryptographic proof. Validation also requires a matching digest. A DS-LINK RRset MAY contain multiple records for different DNSKEYs, DNSKEY algorithms, or digest algorithms. An unknown Digest Type MUST NOT be treated as a successful match. If a validator supports none of the digest types in the DS-LINK RRset, that DS-LINK path cannot establish a secure delegation.

### 5.2. Key Digest Calculation

A Key digest is calculated over the RDATA of one DNSKEY RR at the apex of the delegated zone. The DNSKEY RDATA includes the flags, protocol, DNSKEY Algorithm, and public key fields defined in [RFC4034].

A validator MUST compare a DS-LINK RR only with a DNSKEY RR whose calculated Key Tag and DNSKEY Algorithm match the corresponding DS-LINK fields. The validator MUST compute the digest over the canonical RDATA of the candidate DNSKEY RR using the digest algorithm identified by the DS-LINK RR’s Digest Type field. The computed digest MUST match the contents of the DS-LINK RR’s Digest field.

The Digest Type field in a DS-LINK RR uses the digest algorithm values in the existing DNSSEC Delegation Signer (DS) Resource Record (RR) Type Digest Algorithms registry. It identifies the hash function applied to the DNSKEY RDATA. The DS-LINK digest input is defined in this document and does not include the DNSKEY owner name. The special DS-LINK Digest Type defined in Section 3 MUST NOT be used as the Digest Type in a DS-LINK RR.

A validator MUST support SHA-256 (Digest Type 2), as required for DS processing.

## 6. Validator Processing

A validator MUST use a DS RR or a ds-link value in a DELEG RR to establish an authentication path only if the RRset containing it has been validated as Secure. A successful DELEG-derived path does not require a Secure DS RRset or authenticated denial of DS.

A DS-LINK target name is usable only when obtained from either an authenticated DS RR whose Digest Type is the DS-LINK Digest Type or an authenticated DELEG RRset containing the ds-link Delegation Information key.

If a DS Pointer RR in a Secure DS RRset does not conform to the format requirements in Section 3, the validator MUST treat the authentication path associated with that RR as Bogus.

The following requirements apply whether the target name was obtained from a DS Pointer RR or from a ds-link value in a DELEG RR:

- The target name MUST NOT be equal to or a subdomain of the delegated name.
- It MUST NOT follow CNAME or DNAME redirection or accept a DS-LINK RRset synthesized from a wildcard.

If the target name is equal to or a subdomain of the delegated name, or if the validator authenticates a response showing that the target lookup was redirected or that the DS-LINK RRset was synthesized from a wildcard, the path is Bogus.

For each usable DS-LINK target name, the validator performs the following steps:

1.  Query the target name for the DS-LINK RR type.

2.  Validate the target DS-LINK RRset or a denial of its existence using ordinary DNSSEC validation. The authentication chain MUST NOT use DS-LINK at any delegation or depend on the DNSKEY RRset of the delegated zone being authenticated.

    - If the target RRset validates as Secure under these restrictions, proceed to step 3.

    - If a Secure denial proves that the target RRset does not exist, the path is Bogus. The path is also Bogus if the target RRset is Insecure or if validation of the target RRset or its denial results in Bogus.

    - If the validator cannot obtain enough data to determine the security status of the target RRset or its denial, the path is Indeterminate.

3.  If the authenticated DS-LINK RRset contains at least one otherwise usable RR, and each such RR specifies an unsupported digest algorithm or an unsupported DNSKEY algorithm, the validator MUST classify this path as unsupported and stop evaluating it.

    Otherwise, retrieve the delegated zone's apex DNSKEY RRset and the RRSIGs that cover it.

4.  For each DS-LINK RR whose digest algorithm and DNSKEY algorithm are both supported, consider each DNSKEY RR in the delegated zone's apex DNSKEY RRset. A DNSKEY RR is an eligible match if:

    - its Zone Key flag is set,
    - its calculated Key Tag and DNSKEY Algorithm match the corresponding fields in the DS-LINK RR, and
    - the digest computed over its canonical RDATA using the specified digest algorithm matches the DS-LINK RR's Digest field.

5.  Use the eligible matching DNSKEY RRs to validate an RRSIG covering the apex DNSKEY RRset, following [RFC4035]. If any eligible matching DNSKEY validates an RRSIG, the DNSKEY RRset is Secure and this path succeeds.

6.  If this path has not succeeded and the validator cannot obtain the data needed to complete validation, the path is Indeterminate. If the validator has the required data and no eligible matching DNSKEY validates an RRSIG covering the DNSKEY RRset, the path is Bogus.

A DS-LINK RRset contains only DNSKEY key tags, algorithm identifiers, and DNSKEY digests. It does not identify another DS-LINK RRset. Because the target RRset’s DNSSEC chain MUST NOT use DS-LINK, a DS-LINK path requires at most one DS-LINK target lookup. The validator still performs the ordinary DNS queries needed to retrieve and validate that chain, subject to its normal resource limits.

The validator processes conventional DS records according to the DNSSEC specifications. The following rules apply across all authentication paths, including conventional DS paths and DS-LINK paths derived from DS Pointer RRs or DELEG ds-link values.

If any path authenticates the delegated zone’s apex DNSKEY RRset, the validator MUST treat that RRset as Secure regardless of the outcomes of other paths.

Otherwise, the delegation result is Indeterminate if at least one path is Indeterminate, or Bogus if at least one path is Bogus. If every candidate path is unsupported, the validator MUST treat the delegation as Insecure, following the existing DNSSEC behavior for unsupported DS records [RFC4035][RFC6840].

## 7. Backward Compatibility

A validator that does not implement the DS-LINK Digest Type will not follow the referenced DS-LINK RRset. If the DS RRset contains only a DS Pointer RR, that validator follows its existing behavior for unsupported DS Digest Types.

## 8. Security Considerations

### 8.1. Threat Model

The security objective of DS-LINK is to allow a validator to authenticate the DNSKEY RRset of a delegated zone using a DNSKEY digest in a DNSSEC-secure DS-LINK RRset. The DNSKEY digest is usable only when the validator has authenticated the DS Pointer RR or DELEG data that identifies the DS-LINK target, and has independently validated the DS-LINK RRset as Secure.

This mechanism assumes that the validator has a configured trust anchor, that the DNSSEC algorithms and digest algorithms in use remain secure, and that the private keys needed to sign the delegating zone and the DS-LINK target zone have not been compromised. A DS-LINK RRset in an Insecure zone MUST NOT be used to authenticate a delegated zone. The DNSSEC chain used to authenticate the DS-LINK RRset MUST NOT depend on the DNSKEY RRset of the delegated zone that the DS-LINK RRset is intended to authenticate.

An attacker may observe, inject, modify, replay, or suppress DNS messages. Without compromising a relevant signing key or breaking the cryptographic algorithms in use, such an attacker cannot cause a validator to accept modified DS, DELEG, DS-LINK, or DNSKEY data as Secure. An attacker may, however, delay or prevent the retrieval of required data, causing validation to fail. DNSSEC does not provide confidentiality or protection against denial-of-service attacks as described in Section 4 of [RFC4033].

Compromise of the delegating zone's signing key can allow an attacker to change or remove the DS Pointer RR or DELEG data, just as it can allow changes to conventional DS data. Compromise of the DS-LINK target zone's signing key can allow an attacker to publish altered DS-LINK DNSKEY digests. All delegations that rely on that target are exposed to such changes. If the attacker can also cause a matching DNSKEY RRset and signatures to be served for a delegated zone, the attacker may be able to make that zone validate with the substituted key. Compromise of a delegated zone's signing key remains sufficient to compromise that zone; DS-LINK does not prevent this.

### 8.2. Additional Considerations

The Key Tag is only an identifier to help select DNSKEY RRs. It does not provide cryptographic protection. Security depends on matching the DNSKEY Algorithm and the digest of the canonical DNSKEY RDATA. A weakness in a digest algorithm may allow an attacker to construct a different DNSKEY RDATA with the same digest. Implementations and operators MUST follow the applicable recommendations for the DS Digest Algorithms registry.

A previously signed DS-LINK RRset may remain usable while its signatures are valid and cached. DS-LINK does not add a freshness or rollback mechanism beyond normal DNSSEC signature validity and DNS caching. Operators need to coordinate DS-LINK updates, DNSKEY changes, signature lifetimes, and TTLs so that validators can authenticate the intended keys throughout a rollover.

Processing a DS-LINK reference requires an additional lookup and DNSSEC validation work. Implementations MUST apply their normal limits on DNS message size and query resource use.

## 9. IANA Considerations

IANA is requested to allocate a value for the DS-LINK Digest Type in the existing DNSSEC Delegation Signer (DS) Resource Record (RR) Type Digest Algorithms registry. This value is a special-purpose indicator and does not identify a cryptographic digest algorithm. The registry entry MUST identify the value as a DS-LINK reference indicator, not as a digest algorithm. DS-LINK RRs use the existing digest algorithm values in the same registry, as specified in Section 5.2.

IANA is requested to allocate a DNS Resource Record Type for DS-LINK from the DNS Parameters RR TYPE registry.

IANA is requested to allocate a value in the DNS Security Algorithm Numbers registry for the DS-LINK indicator. The value is used only in the Algorithm field of a DS RR whose Digest Type is the DS-LINK Digest Type. It does not identify a cryptographic algorithm and MUST NOT be used in DNSKEY or RRSIG RRs. The DNSKEY Algorithm field in a DS-LINK RR continues to identify the algorithm of the DNSKEY to which that DS-LINK RR applies.

IANA is requested to add the following entry to the "DELEG Delegation Information" registry defined in Section 8.2 of [I-D.ietf-deleg]:

- Name: `ds-link`
- Meaning: Name of a DS-LINK RRset used to authenticate the DNSKEY in the delegated zone.
- Reference: This document
- Change Controller: IETF
- Number: TBD

## 10. Acknowledgments
