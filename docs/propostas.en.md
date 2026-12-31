# Programmable Financial Infrastructure — Proposals for Public Debate

> ## Opening note — ideas open to application and implementation
>
> The ideas brought together in this document were originally submitted as proposals to the **Drex pilot**, the digital currency platform of Banco Central do Brasil, and are now published for **public debate**.
>
> **Any country, government, central bank, public body or regulator, institution or company may apply and implement these ideas — in whole or in part, where applicable to its competence and its legal order — adapting them to its own reality, without need for authorization from anyone.** They are offered for public debate and use: they do not belong to an author, to a body or to a country, and no chapter should be read as addressed exclusively to Brazil, even though several examples start from the Brazilian experience of Pix and Drex.

## Preamble

The ideas brought together in this document were originally formulated and submitted as proposals to the Drex pilot, the digital currency platform of Banco Central do Brasil, in the context of the debates on the modernization of the Brazilian financial system and the success of Pix as a public infrastructure for instant payments.

They are now published, brought together, organized and refined, with a broader purpose: **to serve public debate**. None of them is addressed to a specific authority, and none depends on a single country or institution. Where applicable, each proposal may be adopted, adapted or criticized by **any country, public body, central bank, regulator, financial institution or company**, in compliance with the local legal order and the competences of each entity.

This document has no identified author and does not represent the official position of any institution. It is an open contribution: texts, system designs and implementation roadmaps are offered for discussion, testing and collective improvement. Where a proposal depends on a law, on a specific regulator or on infrastructure that does not yet exist, that is stated expressly — because an idea only contributes to the debate when its limits are as clear as its promises.

## Common principles

Five principles run through all the proposals:

1. **Verifiability.** Every relevant document, security, receipt or financial record must be capable of being checked by whoever depends on it, without relying on the word of whoever issued it.
2. **Reliable and, where appropriate, immutable record.** Distributed records (blockchain/DLT) and qualified digital signatures must replace easily tampered files whenever the integrity of the record is the legal asset being protected.
3. **Selective disintermediation.** Intermediaries must be eliminated where they only add cost and friction, and maintained where they perform a real function of risk management, credit or user protection. Disintermediating is not an end in itself: it is a means to reduce cost without transferring hidden risk to the weakest link.
4. **Inclusion and proportionality.** No innovation may exclude those who do not have a recent smartphone, stable connectivity or digital familiarity. Every solution must provide for an alternative channel, limits proportional to the risk and gradual implementation.
5. **Phased implementation, with measurable pilots.** No proposal should be born mandatory and universal. The correct path is: study, controlled pilot, public evaluation of results, gradual expansion and, only then, possible mandatory adoption.

---

## 1. Verifiable bank receipts: digital signature and QR Code

**The problem.** Transfer and payment receipts circulate today, to a large extent, as easily editable images or PDFs. Widely reported cases of falsified receipts — used, for example, to simulate donations and payments that never occurred — show the seriousness of the flaw: whoever receives a receipt, in general, has no practical means of checking whether the transaction existed. The fraud harms bona fide third parties, erodes trust in the payment system and violates the principle of objective good faith (art. 422 of the Brazilian Civil Code) that must govern economic relations.

**The proposal.** Every receipt for a financial transaction issued by an authorized institution must contain: (i) a qualified digital signature of the issuing institution, guaranteeing authenticity and integrity; and (ii) a QR code (or equivalent identifier) that allows any interested party to verify, through an official channel of the institution or a regulated verification service, whether that transaction exists, with corresponding amount, date and parties — displaying only the data necessary for the check, and nothing beyond that.

**How it works.** Verification does not expose anyone's account: the code carries an opaque identifier and a signature; the verification service responds only "matches / does not match" for the data presented by whoever queries (amount, date, beneficiary). It is the same model already used to verify the authenticity of court documents and electronic invoices.

**Why the current document is not proof — and the signed one is.** Today's receipt is delivered on thermal paper, which fades with time, or as an unsigned PDF, editable by anyone: challenged in court, it falls under the weak rule for reproductions (in Brazil, CPC/2015, art. 422, § 1: a challenged image requires electronic authentication that the customer does not have, because the bank never gave him any). The signed receipt reverses the position: Provisional Measure No. 2,200-2/2001, art. 10, § 1, presumes true, in relation to the signatory, the statements of an electronic document produced with ICP-Brasil certification (corresponding civil rule: Civil Code, art. 219); Law No. 14,063/2020, art. 4, classifies that signature as qualified, the one with the highest reliability, and already requires it for issuing electronic fiscal invoices (art. 5, § 2, III); and the CPC, art. 411, II, considers authentic a document whose authorship is identified by a legal means of certification, including electronic. On the consumer side, the Consumer Protection Code guarantees adequate and clear information (art. 6, III) and facilitation of the defence of the consumer's rights, with reversal of the burden of proof when he is at a disadvantage (art. 6, VIII) — a disadvantage that here is technical and informational, since all the transaction records sit on the bank's side; handing him verifiable proof resolves that asymmetry at the source, not in litigation.

**Offline verification and the lesson of the fiscal invoice.** The QR payload must be signed — essential data, hash and signature — so that checking can be done with no network and without querying the issuer, using the institution's official public key; the online channel is a second channel (confirming, for example, that there was no reversal), never the only verification path. This is the design Brazil already operates for the fiscal document: the NF-e/NFC-e is an XML signed with ICP-Brasil and authorised by the state tax authority, with a 44-digit access key printed even on the auxiliary paper document (DANFE) and public consultation open to anyone. If selling a good requires a signed, verifiable document, paying for that good cannot require less. Paper, finally, excludes no one: the signed QR printed on the paper itself makes it verifiable, and the signed digital copy can be reprinted without loss — the proof is in the signed bytes, not in the support that fades.

**Who implements it and indicative legal basis.** The central bank, as regulator of payment arrangements (in Brazil, Law No. 12,865/2013), can impose the standard on participants; the validity of the qualified electronic signature is already recognized (in Brazil, Provisional Measure No. 2,200-2/2001, which establishes ICP-Brasil, and Law No. 14,063/2020). The Law on Access to Information and the Consumer Protection Code reinforce the duty of clear and verifiable information.

**Risks and safeguards.** The main risk is privacy: verification must be designed so as not to leak balance, history or unnecessary data (minimization, under the terms of the LGPD — Law No. 13,709/2018). There must be a verification channel accessible to those who do not have a smartphone (query by alphanumeric code through a telephone or in-person channel).

**Phases.** Voluntary pilot with the largest institutions; standardization of the format; gradual mandatory adoption, starting with receipts for transfers above a certain amount and for transactions used as proof before third parties.

## 2. End of paper: credit instruments exclusively in electronic form

**The problem.** Physical cheques, paper bills of exchange (duplicatas) and physical promissory notes concentrate classic frauds: forgery, issuance without funds, theft of cheque books and unrestrained issuance without registration. Recent major corporate crises have shown another side of the same problem: companies capable of issuing volumes of securities and obligations far beyond their real capacity, in an environment of low visibility for creditors and regulators. Paper is, at the same time, fragile against fraud and opaque against abuse.

**The proposal.** Cheques, duplicatas, promissory notes and other credit instruments shall exist **exclusively in electronic form**, with: (i) issuance and circulation registered with an authorized registrar or in a supervised central registry; (ii) strong authentication of the issuer and instant validation mechanisms (including QR Code); (iii) in the case of the electronic cheque, a settlement guarantee designed so as to eliminate issuance without provision — by prior blocking of funds or by a guarantee from the institution, according to the model adopted; and (iv) **prudential issuance limits** linked to the demonstrable financial capacity of the issuer, analogous to the limits already applied to bank credit.

**Who implements it and indicative legal basis.** The central bank and the legislature, with the market regulators (in Brazil, CVM for securities). Brazil has already taken steps in this direction: the book-entry duplicata (duplicata escritural) was established by Law No. 13,775/2018 and regulated for registration with entities authorized by Banco Central do Brasil — the proposal generalizes and completes this path, including cheques and promissory notes. The Cheque Law (Law No. 7,357/1985) would need legislative revision.

**Risks and safeguards.** Digital exclusion of small issuers (mitigate with assisted channels and long transition periods); concentration of registration in a few registrars (mitigate with mandatory interoperability and supervision); and the risk that poorly calibrated issuance limits stifle legitimate commercial credit (mitigate with limits based on real billing data and periodic review).

**Phases.** Consolidation of the book-entry duplicata; electronic cheque optional and then exclusive for legal entities; final transition from paper with a broad deadline and inclusion campaigns.

## 3. Pix Card and open terminals: paying without card schemes

**The problem.** In the traditional card model, each transaction passes through card schemes, acquirers, gateways and processors, and each link charges. The final cost falls on the merchant and, embedded in prices, on the consumer. Merchants also pay rent or recurring fees for point-of-sale terminals. Benefits such as meal vouchers and food vouchers suffer the same problem to an extreme degree: high fees make establishments refuse the cards, and the rigid separation between "meal" and "food" prevents the worker from using the balance where they really need it.

**The proposal.** Create a **payment instrument native to Pix** — a card (and equivalents) that moves the user's account directly through the public instant payments infrastructure, without traditional card schemes or acquirers. Four measures follow from it:

1. **Varied physical forms:** in addition to the card, wearable devices and objects with NFC — rings, bracelets, pendants — linked to the account, to pay by tapping without a mobile phone.
2. **Open terminals:** a public and open specification (open source) for a Pix receiving terminal, so that any manufacturer can produce terminals sold once, **without a per-transaction fee** charged by an intermediary of the arrangement.
3. **Flexible benefits:** meal voucher and food voucher balances received in this instrument could be used at any food establishment — restaurant or supermarket — eliminating the artificial segmentation that today harms the worker.
4. **Instant settlement to the merchant**, for the full amount, as already occurs with Pix.

**Who implements it and indicative legal basis.** The central bank owns and regulates the Pix arrangement (in Brazil, the Pix Regulation, annexed to BCB Resolution No. 1/2020) and can create the instrument and the open terminal specification. Making vouchers more flexible depends on law and on the regulator of the worker food programme (in Brazil, Law No. 14,442/2022 and PAT rules), not on the central bank alone — this document records that boundary of competence so that the debate is honest.

**Risks and safeguards.** A dominant public arrangement requires transparent cost governance: the infrastructure has a real cost, which must be made explicit and financed clearly, and not simply transferred. Open terminals require rigorous security certification so as not to become a vector for fraud. Acceptance should start voluntarily and through incentives, not through coercion.

**Phases.** Open specification and certification of terminals; pilot of the instrument with voluntary institutions; gradual integration of benefits, conditional on the applicable legal change.

## 4. A single instrument for all accounts: unified aggregation and blocking

**The problem.** Whoever has accounts at several banks carries several cards, several apps and, in the event of theft, needs to block each instrument separately, bank by bank, while the loss runs on.

**The proposal.** On top of the **Open Finance** infrastructure (consented sharing of data and payment initiation), create: (i) a **unified dashboard** — public or private, provided it is regulated — in which the user sees balances and moves all of their accounts; (ii) the possibility for a **single payment instrument** (the card from the previous chapter, or any card) to route each purchase to the chosen account, or to distribute it among accounts according to a rule defined by the user; and (iii) **unified blocking**: a single command — on the dashboard, by telephone or at any participating institution — immediately blocks all of the user's cards and payment credentials at all institutions.

**Who implements it and indicative legal basis.** The Open Finance regulator (in Brazil, Joint Resolution No. 1/2020 and Banco Central do Brasil rules) and the participating institutions; payment routing uses the payment transaction initiation already provided for in Pix.

**Risks and safeguards.** Aggregation concentrates risk: the dashboard becomes a valuable target. Strong authentication, granular and revocable consent, clear liability for unrecognized transactions and the rule that no aggregator may retain the user's bank credentials are required. Unified blocking, in turn, must have equally secure unblocking, so as not to become a tool of persecution or fraud.

**Phases.** Unified blocking first (a pure security measure, with low systemic risk); query dashboard next; multi-account routing last, after liability and user experience tests.

## 5. Digital tab: individual, transparent consumption without queues

**The problem.** Bars, restaurants, nightclubs and concert venues that operate with physical tabs generate a well-known repertoire of conflicts: incorrect notes, loss of the tab with a fine charged, collective tabs imposed on tables and long exit queues for checking and payment.

**The proposal.** A standardized functionality in financial institutions' apps — or in interoperable wallets — by which the customer, upon entering the establishment, performs a **digital entry signature**: an electronic record that links them, individually, to the consumption they make. Each item consumed appears in real time in the customer's app, with price. At the end, the customer pays through their own app and receives an **exit QR Code** to leave without queuing. The entry signature works as electronic acknowledgment of the obligation to pay for what they consume, giving legal security to the establishment against non-payment, and to the customer, against improper charges.

**Who implements it and indicative legal basis.** This is above all a market standard under the supervision of the payments regulator; the validity of declarations of will and electronic contracts derives from the Civil Code and electronic signature legislation. Consumer protection (prohibition of abusive fines for loss of a tab, already recognized in Brazilian consumer case law) is reinforced, and not replaced, by the digital solution.

**Risks and safeguards.** No one can be obliged to have a smartphone to frequent an establishment: the physical means must remain available as an alternative. The presence record generates sensitive location and habit data — it must be minimized, with a short retention period and a prohibition on use for marketing without consent.

**Phases.** Open standard for establishment–wallet integration; voluntary adoption by concert venues and nightclubs (where the pain is greatest); expansion according to acceptance.

## 6. Payments by biometrics: palm of the hand and face

**The problem and the opportunity.** Paying without a wallet, without a card and without a mobile phone is technically possible: payments by palm biometrics and by facial recognition already operate at scale in countries in Asia, including in vending machines and on public transport. Biometrics can also speed up access to events and transport, eliminating queues for checking tickets and documents.

**The proposal.** Create, under regulation, an **opt-in biometric payment credential**: the user registers, once only and with express consent, a biometric template (palm or face) linked to their accounts; at participating establishments and services, they pay or identify themselves by biometrics, with confirmation proportional to the amount. The biometric databases already existing in the State (civil and electoral identification) must **not** simply be opened by API to private operators: the correct design is that of federated verification, in which the operator receives only "matches / does not match", without access to the database.

**Who implements it and indicative legal basis.** The payments regulator for the arrangement; the processing of biometric data is processing of sensitive personal data and requires a strict legal basis, specific consent and an impact report (in Brazil, LGPD, arts. 5, II, and 11).

**Risks and safeguards — this is the chapter in which caution rules.** Biometrics are irrevocable: a password leaks and can be changed; a face cannot. Therefore: membership **always voluntary**, with a guaranteed and equivalent non-biometric alternative; storage preferably in a decentralized model or with mathematical models (templates) protected and segregated by purpose; prohibition of secondary use (surveillance, marketing, mass identification); value limits per biometric transaction; and independent audit. Without these conditions, the proposal must not advance — convenience does not compensate for the creation of a universal identification infrastructure reusable for purposes unrelated to payment.

**Phases.** Closed pilots (public transport in one city, events), published impact assessment, expansion conditional on results and on the opinion of the data protection authorities.

## 7. Multilateral Debt Clearing House

**The problem.** Debts form invisible chains and cycles: A owes B, B owes C, C owes A. Each one waits to receive in order to pay, liquidity becomes trapped and default propagates — even though, in net terms, part of these obligations could simply cancel each other out. The same occurs between companies and the public sector, including with court-ordered credits against the State (in Brazil, precatórios) that take years to become cash, while the same creditor owes taxes or financing.

**The proposal.** A **Multilateral Debt Clearing House**: a regulated environment in which persons, companies and institutions register enforceable credits and debits and consent to participate in clearing rounds. Algorithms identify cycles and chains and propose **set-off proportional to face value**, extinguishing obligations by the lowest common amount and releasing only the net balance. Credits against the public sector, including precatórios, could enter as a set-off asset against debits of the same holder owed to the public sector, within the constitutional and legal limits of each credit.

**Who implements it and indicative legal basis.** Set-off is a classic institute of private law (in Brazil, Civil Code, arts. 368 to 380), but organized multilateral set-off requires a law or regulation governing membership, the enforceability of admitted credits, secrecy and effects on third parties; operation would fall to a market infrastructure authorized and supervised by the central bank and, depending on the assets, by CVM. With precatórios, the chronological order and their own constitutional rules are respected (in Brazil, art. 100 of the Constitution) — the clearing house cannot become a shortcut that jumps the constitutional queue.

**Risks and safeguards.** Bad or litigious credits cannot contaminate the clearing house: only liquid, certain credits admitted by both parties or approved enter. There is a risk that disguised forced set-off harms creditors who did not join — therefore membership is voluntary and set-off only binds participants as regards the credits they themselves registered.

**Phases.** B2B pilot in delimited production chains; module for set-off with the public sector; gradual opening to individuals with standardized credits.

## 8. Drex for culture, philanthropy and auditable prize draws

**The problem.** Cultural projects have chronic difficulty raising resources; philanthropic campaigns suffer from distrust about the destination of donations; charitable raffles and prize draws operate with little or no verifiability, which invites misappropriation and fraud.

**The proposal.** Use a central bank digital currency (CBDC) — in Brazil, Drex — and smart contracts as a common rail for three applications:

1. **Cultural fundraising:** projects (films, plays, operas, shows) issue registered digital quotas, purchasable directly by the investing public, with a right to a return proportional to and auditable against the project's performance. The public record of the total raised and of the distributions eliminates the black box between producer and investor.
2. **Traceable philanthropy:** donations recorded end to end, with the total raised and destination visible to donors and inspectors, in public accountability dashboards.
3. **Prize draws with verifiable randomness:** the charitable prize draw comes to be executed by a mechanism of public and auditable randomness — for example, derived from unpredictable public sources combined in an open protocol (public blockchain, open code), so that anyone can check, mathematically, that the result was not manipulated.

**Who implements it and indicative legal basis.** The CBDC platform belongs to the central bank; the offering of quotas with a promise of return is, as a rule, a security and depends on the market regulator (in Brazil, CVM, Law No. 6,385/1976) — including in its simplified investment crowdfunding regimes. Prize draws and distribution of prizes depend on specific legal authorization (in Brazil, Law No. 5,768/1971 and rules applicable to charitable entities). This document does not propose circumventing any of these regimes: it proposes giving them a more transparent rail.

**Risks and safeguards.** A cultural quota is not a safe investment: it is a risky investment, and must be sold as such, with limits per non-qualified investor and clear warnings. Traceability of donations must preserve the anonymity of the donor who wishes it (publicity of the recipient's flows, not of the identity of whoever donates).

**Phases.** Philanthropic pilot with audited entities; authorized charitable prize draws in a controlled environment; cultural quotas within the existing regulated crowdfunding regime.

## 9. Tokenization and direct fundraising: companies, shares and real estate funds

**The problem.** Raising resources on the capital market is expensive and intermediated: banks, brokers, custodians and the exchange infrastructure itself charge at each stage, which excludes smaller companies and reduces the investor's return. Trading has hours, settlement has a deadline and distribution of income is a bureaucratic process.

**The proposal.** On top of the CBDC platform and regulated distributed records, allow:

1. **Tokenized issuance of participations:** companies issue quotas or shares in the form of registered tokens, with each investor's ownership recorded in their wallet and income (dividends and interest) distributed automatically by smart contract, in the exact proportion of the participation.
2. **Extended trading and immediate settlement:** regulated markets for tokenized assets may operate in broader windows, with atomic delivery-versus-payment settlement (the asset and the payment change hands at the same instant, eliminating settlement risk).
3. **Digital real estate funds:** real estate investment funds with digital quotas registered on DLT, dividends paid automatically into quota holders' accounts and transparent digital governance — fundraising, allocation and performance visible in real time to quota holders.

**Who implements it and indicative legal basis.** This is, par excellence, territory of the **securities regulator** (in Brazil, CVM), with the central bank providing the settlement rail in CBDC. The proposal is **not** to eliminate the exchange and brokers by decree: it is to allow tokenized issuance and trading to compete with the current model under the same investor protection rules — whoever performs a critical infrastructure function remains regulated, whatever the technology. Regulatory sandbox experiences with tokenization already exist and should be the path.

**Risks and safeguards.** Tokenizing does not clean up a bad asset: a rotten security on blockchain remains rotten. Registration, audit, information duties and administrators' liability remain intact. Secondary market liquidity is not born from technology — it requires market makers and real demand; promises of "instant liquidity" must be treated as misleading advertising when there is no effective market.

**Phases.** Expansion of tokenization sandboxes; tokenized real estate funds with already regulated administrators; extended trading only for asset classes with proven depth.

## 10. Registration of insurance on a public digital platform

**The problem.** Insurance policies — above all life insurance — are documents that the beneficiary often does not even know exist. When the insured dies, families fail to receive indemnities through ignorance, bureaucracy or difficulty locating the policy, while the claim notification and payment process drags on through manual channels.

**The proposal.** Register policies in an immutable and queryable digital registry (on the CBDC platform or in a supervised interoperable registry), so that: (i) each policy has verifiable and intact existence; (ii) in life insurance, once the death is recorded in an official database, the system **automatically notifies the beneficiaries** through their banking apps or official channels; and (iii) once the claim adjustment is approved, payment is made instantly through the payments infrastructure (Pix).

**Who implements it and indicative legal basis.** Insurance is regulated by its own sectoral body (in Brazil, SUSEP and CNSP, under Decree-Law No. 73/1966), not by the central bank. The central bank would be responsible only for the payment rail and, if applicable, the registration platform. Automatic notification depends on integration with the civil registry of deaths, with a legal basis and data protection.

**Risks and safeguards.** Notification cannot precede formal confirmation of death nor expose data to whoever is not a beneficiary. An immutable registry must coexist with the right to rectification of personal data: what is recorded is the cryptographic proof (hash) and the current state, not personal data engraved irreversibly on a public chain. Automation does not eliminate claim analysis nor the legal grounds for denial of coverage — it eliminates only ignorance and unjustified delay.

**Phases.** Registry queryable by the insured themselves; query by beneficiaries; integration with the death registry in a pilot with voluntary insurers.

## 11. Direct account at the central bank and sovereign reserve account

**The problem.** All of the citizen's electronic money is, today, held as a deposit in commercial banks: it is a credit against a bank, subject — even if with guarantees such as deposit guarantee funds, up to certain limits — to the institution's risk. In crises, a run on banks is rational from the individual point of view and devastating from the collective point of view. At the same time, retail access to public securities passes through intermediaries and custody fees that current technology would already allow to be reduced.

**The proposal — in two layers that must not be confused:**

**Layer 1 — Reserve account in CBDC.** Allow persons and companies to maintain a balance directly at the central bank, in official digital currency (Drex), as a **store of value**: this balance is not lent, is not leveraged and does not yield credit to third parties — it is central bank money in digital form, with the same nature as paper money, only electronic. Instant movement and conversion through the public payments infrastructure.

**Layer 2 — Sovereign Account integrated with the Treasury ("Pix Tesouro").** Integrate the retail account with the public digital identity ecosystem and the public securities platform, forming a sovereign wallet: CBDC balance and public securities (including a retail security linked to the basic rate, with a low minimum amount and almost continuous redemption) in the same environment, **without third-party custody fees for individuals**, with primary registration in a ledger under public management. The wallet offers its own means of payment — card with NFC, wearables and, under the strict conditions of chapter 6, biometrics — and the sovereign arrangement must be accepted at the country's payment terminals, under regulated conditions.

**Who implements it and indicative legal basis.** Direct retail CBDC requires, in most countries, a **law** defining its nature, limits and remuneration (in general, none), in addition to central bank design; integration with public securities is a joint act with the National Treasury and the budget legislature. It is not a measure that a regulator takes alone — and this document presents it as a public policy proposal, not as an administrative suggestion.

**Risks and safeguards — this chapter requires frankness.** A direct account without limits can, in a crisis, accelerate digital bank runs and empty bank credit in normal times, making credit more expensive for everyone. For this reason the prudent international design includes: **balance limits per person** calibrated for a reserve and payment function — not for unlimited investment; absence of remuneration or discouraging remuneration above a certain range; orderly conversion and clear communication in stress scenarios; and preservation of banks' role in credit, which the sovereign account does not replace. With these limits, the account works as a safety valve for the citizen without dismantling the credit system; without them, it itself becomes a systemic risk. This document defends the version with limits.

**Phases.** Public impact studies on credit and stability; pilot with low limits and a delimited public; gradual expansion conditional on evidence, with periodic review of limits.

## 12. Registration of cash deposits and tax receipts

**The problem.** Cash is the least traceable link in the system: cash deposits of dubious origin, parallel accounting and sales without tax registration sustain money laundering and accounting fraud, and even make it difficult to verify the prudential obligations of the institutions themselves.

**The proposal.** (i) Cash deposits above limits proportional to the risk shall generate an **immutable digital record and verifiable receipt**, feeding the supervision and accounting of institutions with intact data; (ii) commercial transactions generate an **electronic tax receipt registered** in an intact and auditable infrastructure (permissioned DLT under public governance), linked to the transaction, so that the omission or tampering of sales leaves a detectable trail.

**Who implements it and indicative legal basis.** Anti-money laundering is governed by specific law and by the financial intelligence unit (in Brazil, Law No. 9,613/1998 and COAF); electronic tax documents are the competence of the tax administrations — in Brazil, the electronic invoice is already a consolidated reality, and the proposal extends its integrity logic, it does not create a tax nor a new register of citizens.

**Risks and safeguards.** Financial traceability is power, and power requires restraint: the records serve supervision and the prosecution of illicit acts **through the accesses and authorizations that the law already provides** — not generalized surveillance of lawful purchases. What is recorded is integrity proofs and data required by law, with minimization, tax secrecy preserved and audit trails on who accesses what. Value limits and proportionality avoid burdening small commerce and the informal economy in transition to formality.

**Phases.** Improvement of existing cash records; interoperability between tax authorities and financial supervision; pilot of a DLT receipt only where it adds provable integrity to what already exists.

## 13. Infoproducts and crowdfunding without a platform

**The problem.** Creators of digital products — courses, e-books, subscriptions, independent streaming — and crowdfunding campaigns pay relevant commissions to platforms that, in essence, process payment and display a progress bar. The cost is passed on to the consumer and reduces the margin of whoever produces, especially independents.

**The proposal.** An **open protocol for sales and fundraising with smart contracts** on the CBDC: (i) for infoproducts, payment automatically releases access to the content and passes the amount to the creator, without a payment intermediary beyond the public infrastructure; (ii) for crowdfunding, a public standard contract records contributions, displays in real time the total and the percentage of the goal, and executes objective rules — for example, automatic refund if the minimum goal is not reached by the deadline. All with intact records auditable by any participant.

**Who implements it and indicative legal basis.** The rail belongs to the central bank; the public offering of securities with a promise of return remains under the market regulator when it constitutes a security; donations and pre-sales follow consumer law and the rules of each sector. The protocol is open: private platforms may continue to exist and offer curation, discovery and support — they just cease to be a mandatory toll on payment.

**Risks and safeguards.** Without a platform, the protection some offer also disappears (dispute mediation, curation against scams). The protocol must provide, by design: verified identity of whoever fundraises, clear refund rules displayed before the contribution, and a visible distinction between donation, pre-sale and investment. Standard contract code must be open and audited.

**Phases.** Standard fundraising contract with automatic refund; pilot with creators and charitable campaigns; public library of audited contracts.

## 14. Consortia with smart contracts

**The problem.** The consortium (consórcio) — collective self-financing for the acquisition of goods, very widespread in Brazil — depends on administrators that charge relevant administration fees, with draws and assemblies whose fairness the consortium member cannot verify on their own, and rules whose execution is opaque.

**The proposal.** A consortium platform on CBDC and smart contracts: groups can be formed with public and immutable rules (quota amount, term, draw and bid criteria), contributions and awards recorded transparently, and **draws executed with the verifiable randomness** described in chapter 8. Automation reduces operating cost and, therefore, the administration fee; opening the formation of groups to different administrators — and, in a more advanced design, to communities with contracted guarantee — increases competition.

**Who implements it and indicative legal basis.** In Brazil, consortia are regulated by Banco Central do Brasil (Law No. 11,795/2008): it is one of the cases in which competence lies directly with the financial system regulator. The guarantee against group default still requires a reserve fund and, depending on the design, real guarantees — a smart contract executes a rule; it does not create solvency.

**Risks and safeguards.** Decentralizing the creation of groups without loosening supervision is the critical point: administrators remain authorized and responsible, groups continue with a mandatory reserve fund and the smart contract must be approved. Participant default continues to exist — what changes is the transparency of management and the verifiability of draws.

**Phases.** Pilot with an authorized administrator and a delimited group; approval of standard contracts; gradual opening.

## 15. Product authenticity: origin registry against counterfeiting

**The problem.** Adulterated premium drinks, counterfeit luxury articles, parts and regulated products without provenance: counterfeiting harms consumers (including with health risk), destroys brands and feeds a criminal economy. Today, the consumer has no way to verify the origin of what they buy.

**The proposal.** An **authenticity registry anchored in public distributed registration infrastructure** (the CBDC platform or an interoperable registry): the manufacturer assigns to each unit or batch a unique identifier whose cryptographic proof (hash) is registered at the moment of production. The product carries a QR Code; by scanning it, the consumer verifies, in an official or open app, origin, batch, date and registered distribution chain — and, in the resale of valuable goods, the history of transfers. Sustainability and production chain information (origin of inputs, certifications) can accompany the registry, allowing informed consumption choices.

**Who implements it and indicative legal basis.** A typical cooperation initiative: industry and retail register; the State provides or certifies the registration infrastructure and the framework for consumer protection and industrial property (in Brazil, Law No. 9,279/1996 and the Consumer Protection Code). It does not require a new law to begin: it requires a common standard and governance.

**Risks and safeguards.** The registry proves that *that identifier* was registered by the manufacturer — it does not prevent, alone, a counterfeiter copying a valid QR for a fake product. Mitigations: identifiers with verifiable use (the system detects duplicate scans in incompatible locations), combined physical security elements and integrated reporting channels. The registry also cannot become an anticompetitive barrier against small producers: registration costs must be proportional and the standard, open.

**Phases.** Pilots in high-risk categories (premium drinks, high-cost medicines where sectoral regulation allows, auto parts); open verification standard; expansion by sectoral adherence.

## 16. Payments inside messengers: groups, communities and condominiums

**The problem.** The Brazilian's collective financial life happens inside messaging apps: groups of churches and communities raise funds for works and social actions; neighbours organize collections (vaquinhas); condominiums charge fees, vote and render accounts — almost always with improvised controls, spreadsheets and loose receipts, without transparency for participants.

**The proposal.** A **public and regulated API for payments and records for messengers**, connected to the public payments infrastructure and, where applicable, to the CBDC, allowing messaging apps to offer, inside groups: (i) **fundraising with a transparent dashboard** — all members see the total raised and destination, with verifiable receipts (chapter 1); (ii) **charitable draws and raffles with verifiable randomness** (chapter 8), when legally authorized; (iii) for **condominiums**, a complete module: payment of the condominium fee through the messenger itself, intact registration of minutes and documents, and **remote voting with secrecy when required and a result verifiable by all condominium owners**.

**Who implements it and indicative legal basis.** The API and the rails belong to the payments regulator and the CBDC operator; messengers join as channels, without becoming financial institutions. Condominium voting follows civil law and each condominium's conventions (in Brazil, the Civil Code already admits virtual assemblies, Law No. 14,309/2022); prize draws follow their own authorization legislation.

**Risks and safeguards.** A messenger is not a vault: balances stay with financial institutions and in the CBDC, never "inside" the messaging app. Social groups involve vulnerable people (the elderly, faith communities): limits, clear confirmations before each payment and designed combat against scams that use the official appearance of the channel are required. Voting and donation data follow minimization and secrecy according to purpose.

**Phases.** Simple fundraising with a public dashboard in the group; condominium module with partner administrators; prize draws only where and when authorized by law.

## 17. Drex Forex and transparent capitalization

**The problem.** Foreign exchange is expensive, slow and concentrated: exchanging reais for foreign currency — to travel, import, invest or receive remittances — passes through correspondents, opaque spreads and limited hours. At the other extreme of retail, capitalization bonds (títulos de capitalização) and popular products with associated prize draws have a public history of opacity: confusing rules, disappointing returns and draws that the consumer cannot audit, with public cases of losses and conflicts between consumers and institutions.

**The proposal — in two axes:**

**Axis A — Tokenized foreign currencies (Drex Forex).** On the CBDC platform, issue digital representations of foreign currencies (dollar, euro, yen, Swiss franc and others), **backed by reserves or corresponding assets**, tradable in **regulated liquidity pools** with continuous operation and immediate settlement, integrated with a **cross-border Pix** interoperable with instant systems of other countries. The design mirrors what decentralized finance has shown to be possible in automation and transparency — but with a sovereign issuer, verifiable backing, prudential supervision and anti-money laundering rules. Public and auditable backing reports are a condition of existence of the product, not an accessory.

**Axis B — Transparent capitalization.** Migrate capitalization bonds and associated prize draw products to issuance and draws on the public platform: rules in clear language registered in advance, returns calculated by a public formula and **draws with verifiable randomness** (chapter 8), with the whole history auditable by any participant. Models whose profitability and fairness cannot be publicly demonstrated should not continue to be sold at retail.

**Who implements it and indicative legal basis.** Foreign exchange and reserves belong to the central bank and foreign exchange law (in Brazil, Law No. 14,286/2021, the new foreign exchange framework); the issuance of tokenized foreign currency backed by another country's reserves realistically requires agreements between central banks or backing in market assets — this document records that the institutional design is the difficult part, not the technology. Capitalization bonds, in Brazil, are regulated by SUSEP; migrating the rail does not change the regulator, it changes auditability.

**Risks and safeguards.** Foreign currency that is too easy in retail hands can accelerate informal dollarization and flight in crises: limits per user, declared purpose, full foreign exchange supervision and implementation starting with remittances and small-value foreign trade. Liquidity pools require regulated market makers and rules against manipulation. As for capitalization, transparency does not turn a bad product into a good one: return formulas must be comparable to simple alternatives (such as savings and public securities), in a mandatory public simulator.

**Phases.** Studies with other central banks and remittance pilots; institutional pools before retail; transparent capitalization first in new products, without forced migration of existing stock.

## 18. Drex for leasing, factoring, rental and lease

**The problem.** Classic operations for financing and use of assets — leasing, operating and rural leasing, rental of goods and factoring (advance of receivables) — move with paper contracts, dispersed registries, manual verification of ownership and high operating cost, which falls on small and medium-sized companies precisely when they need liquidity.

**The proposal.** A **layer of smart contracts and registration on the CBDC** for these operations: (i) executable standard contracts, in which recurring payments, maturities, penalties and return of the asset are executed automatically according to the clauses; (ii) intact and unique registration of ownership of receivables, so that the same receivable cannot be assigned twice — the classic factoring fraud; (iii) automatic delivery-versus-payment settlement on assignment of credits, giving immediate liquidity to whoever advances; and (iv) integration, via APIs, with the management systems (ERPs) of companies and of the institutions operating these markets, including in agribusiness (rural leasing and machinery leasing).

**Who implements it and indicative legal basis.** The rail and the registry are infrastructure regulated by the central bank (in Brazil, the registration of receivables is already disciplined and operated by authorized registrars — the proposal connects it to settlement in CBDC); contracts follow private law and sectoral laws (financial leasing, Law No. 6,099/1974; factoring/commercial promotion, under the applicable discipline). CVM participates when receivables are packaged into funds or securities.

**Risks and safeguards.** Automating an unfair clause is efficient injustice: smart contracts for retail and small companies must use approved models, with non-waivable protective clauses and a human channel for contestation. Programming errors require code governance (audit, versioning, supervised correction mechanism). Automatic enforcement of guarantees must respect due process and legal limits on collection.

**Phases.** Unique anti-double-assignment registry of receivables connected to settlement; standard leasing and rental contracts with voluntary institutions; integration with ERPs and sectoral expansion.

---

## Closing: common implementation roadmap

The eighteen proposals share the same responsible path:

1. **Public study** — regulatory, data protection and financial stability impact analysis, published for comments.
2. **Controlled pilot** — delimited public and scope, success criteria defined *before* the start, results published at the end, including failures.
3. **Gradual expansion** — enlargement by value ranges, public and territory, with review of limits at each stage.
4. **Independent evaluation** — public and continuous metrics: cost per transaction, settlement time, fraud rates, complaints per user, inclusion (use by income range, age and region) and effects on credit and competition.
5. **Reversibility** — no stage should create irreversible dependence before proving its value; previous channels are only switched off when the substitute is proven accessible to all.

**Governance.** Each proposal indicates its natural implementer — central bank, market regulator, insurance regulator, Treasury, legislature or regulated private sector — because attributing everything to a single body is the fastest way for a good idea to die in the wrong drawer. Where competence is shared, coordination must be formal and public.

**Invitation.** This document is a contribution to public debate. It may be reproduced, translated, criticized and adapted, in whole or in part, by any person, institution or country, with indication of this source. Financial infrastructure ideas belong, ultimately, to the societies that use them: may they therefore be discussed in the light of day, with numbers, pilots and evidence — and adopted only where they demonstrate, in practice, that they make people's financial lives cheaper, safer and freer.
