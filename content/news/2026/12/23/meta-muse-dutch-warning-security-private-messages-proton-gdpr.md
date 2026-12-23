---
title: "Meta Muse: Dutch warning over access to other people’s messages"
slug: "meta-muse-dutch-warning-security-private-messages-proton-gdpr"
date: "2026-12-23T20:00:00Z"
category: "ai"
translationKey: "meta-muse-consumentenbond-privacy-security-2026-12"
editorial_source: "Consumentenbond, 22 December 2026; Meta Muse EU launch and privacy documentation; Proton Mail support; GDPR and EDPB Opinion 28/2024"
source_url: "https://www.consumentenbond.nl/acties-claims/nieuws/2026/ai-hulpje-muse-heeft-serieuze-gebreken"
author: "Metaadvisor.eu"
image_url: "/images/AI-general/Meta-Muse-AI-Dutch-consumer-security-warning.jpg"
featured_image: "/images/AI-general/Meta-Muse-AI-Dutch-consumer-security-warning.jpg"
image: "/images/AI-general/Meta-Muse-AI-Dutch-consumer-security-warning.jpg"
thumbnail: "/images/AI-general/Meta-Muse-AI-Dutch-consumer-security-warning.jpg"
image_alt: "Illustration of the Dutch consumer organisation’s warning about Meta Muse security and privacy risks."
image_credit: "Metaadvisor.eu"
tags: ["Meta", "Muse", "WhatsApp", "Consumentenbond", "AI Agents", "Proton Mail", "Privacy", "GDPR", "Interests.md", "Data Protection", "Business Email", "Cybersecurity"]
description: "On 22 December, Consumentenbond advised against using Muse for now because of security and privacy risks. We explain access to other people’s messages, Proton Mail, Interests.md and the GDPR."
summary: "On 22 December, Consumentenbond advised against using Muse for now because of security and privacy risks. We explain access to other people’s messages, Proton Mail, Interests.md and the GDPR."
categories: ["ai"]
localization_review_sha256: "af861928e004d8d32db5786ed67beed9b4991dda63a8f7288cfe1b1c15cbc77a"
---

*The cover image is illustrative.*

**On 22 December 2026, the Dutch consumer organisation Consumentenbond published a warning about serious security and privacy risks associated with Meta Muse, a new AI agent capable of carrying out tasks on behalf of users. After several days of testing, the organisation identified seven areas of concern and advised consumers not to use Muse for the time being.**

One of the most important findings also concerns people who have never installed Muse, connected it to their accounts or granted Meta permission to read their messages. If the recipient of their email connects their own inbox to the agent, Muse can gain access to the contents of messages sent to that recipient by other people.

This is not evidence that Muse can break into anyone's email inbox. It concerns potential access to copies of private or business correspondence already present in another, connected account. This very distinction raises important questions for Proton Mail users, businesses and the protection of personal data under the GDPR.

## What is Meta Muse?

In December 2026, Meta began expanding the availability of its personal AI agent Muse in the European Union, including access through WhatsApp. Unlike a conventional chatbot that answers questions, Muse can, with the user's authorisation, carry out tasks in external applications and connected accounts.

The agent is designed as an assistant capable of:

* reviewing and organising email;
* preparing replies, summaries and reminders;
* assisting with travel planning and bookings;
* researching products and services;
* helping to deal with complaints and other administrative tasks;
* continuing to perform assigned activities after the user closes the application.

Connections to external services are established using so-called connectors, integrations through which users grant a certain scope of access to accounts and data. Meta says that the agent must request user confirmation for certain sensitive actions, such as financial transactions. Such confirmations do not eliminate every risk associated with the initial access to and processing of data.

## Why does Consumentenbond advise against using Muse for now?

Consumentenbond did not simply repeat somebody else's warning: it tested how the agent works. The Dutch organisation identified seven problematic areas encompassing the platform's security, privacy and business model.

| Area | Why it is a concern |
|---|---|
| User privacy | The agent can obtain broad access to data required to carry out tasks |
| Other people's privacy | Information about people who do not use Muse is also processed |
| Cybersecurity | Access to connected services increases the consequences of a security flaw or manipulation of the agent |
| Psychological influence | A personal AI assistant may influence users' decision-making and trust |
| Errors and reliability | The agent may misunderstand a request or perform a task differently from what the user intended |
| Commercial recommendations | Questions arise about the independence of recommendations and the influence of the advertising business model |
| Market power | Linking shopping, communication, recommendations and access to services may increase the influence of a single platform |

The organisation's warning is particularly important because the benefits and convenience enjoyed by a Muse user should not be considered separately from the risks to those who communicate with that person. According to Consumentenbond, when connecting an inbox, users were not shown an adequate warning about potential access to confidential messages from other people who might not agree to it.

## How can Meta access your messages if you have never used Muse?

When you send someone an email, the message generally exists in several places: a copy of the sent message in your account and a copy of the received message in the recipient's account. The recipient can reread, forward or save the message, or authorise other programs to access their inbox.

If the recipient connects the inbox to an AI agent authorised to read email, the agent can process the available copy of your message. It does not need to be granted access to your account, and you do not need to be a user of the same AI product.

In its Muse documentation, Meta also explains its processing of information about non-users, including situations in which a Muse user forwards communications to the agent or someone communicates through an address associated with the agent, such as one on the muse.ai domain.

**Important: accessing a copy of a message in the recipient's account is not the same as breaking into the sender's account.** But for someone whose information is contained in the message, the practical consequence may be that an additional platform processes it, even though that person has never used the platform or knows it is involved in the communication.

## Does Proton Mail protect against this kind of access?

Proton Mail can protect the privacy and security of content within its own system. Messages between Proton users can be end-to-end encrypted, and Proton also encrypts stored messages to limit access to their contents on its infrastructure.

However, the type of protection depends on whom you send a message to and how. An ordinary email sent from Proton Mail to Gmail, Outlook or another external service is not automatically end-to-end encrypted between the two people. Standard TLS protects the communication in transit, but the recipient's mail service can process the content of a normally delivered message.

Example:

1. You use Proton Mail and send a business proposal to a business associate.
2. The associate uses Gmail or another supported email service.
3. Your message is delivered normally to their inbox and they can read it.
4. The associate connects their inbox to Muse and authorises access to messages.
5. Depending on the permissions, Muse can review the available copy of the proposal in the associate's account.

For such access, the agent does not need to obtain your Proton Mail password. It obtains the data from a source that has already received your email.

| Can Muse access...? | Answer, provided you have not connected your own account |
|---|---|
| Your entire Proton Mail account | No, not merely because another person connected their own inbox |
| A message you sent to a connected Gmail account | Yes, if the message is accessible to the connector and within the authorised scope |
| Earlier correspondence with that person | Potentially, if the earlier messages are still in the connected account |
| An attachment you sent | Potentially, depending on permissions, supported formats and the agent's tasks |
| Future messages to the same person | Potentially, while access remains enabled and within its scope |
| Your messages to other people that are not in the connected account | Not solely through this integration |
| Your files, contacts or calendar in Proton | Not automatically; separate access or copies of those data in a connected service would be required |

Proton also provides password-protected messages for external recipients, as well as PGP communications when correctly configured between the participants. With such methods, the recipient's ordinary inbox does not necessarily contain a readable message in the same way as standard email. Any password used should be transmitted through a separate secure channel.

Nevertheless, no form of encryption can prevent a legitimate recipient from copying the contents after decryption and making them available to an AI agent themselves. Technical protection of delivery and the recipient's right to further process the information are two different things.

{{< support1 >}}

## Interests.md – the file connecting the AI agent and advertising

Another feature of Meta Muse, described by the company in its privacy, security and data management documentation, is particularly interesting: **<span style="color:#b91c1c; font-weight:700;">Interests.md</span>**.

It is a separate system file in Markdown format in which Muse, when the relevant connector is enabled, compiles a summary of the user's shopping-related interests and preferences. The agent can read and update this file.

Markdown is a simple text format frequently used for documentation, articles and instructions for AI agents. What matters here is not the format itself, but the purpose of the file: organising knowledge about the user and applying that knowledge in other Meta products within the same Accounts Center.

According to Meta's documentation of 22 December:

* **The Interests Connector is enabled automatically for users who open a Muse account on or after 22 December 2026.**
* Users who registered earlier can enable it separately.
* The interests summary is shared with linked accounts of other Meta products in the same Accounts Center to personalise content, recommendations and advertising.
* Meta says the contents of that summary will not be used to personalise advertising before **31 March 2027**, allowing users to review and edit the file or disable the connector.
* The connector can be disconnected in settings. Meta also states that partner data from connected external services is excluded from the Interests Connector.

For example, if a user discusses buying a new car, travelling to Italy, furnishing a home office or starting a company with Muse, such information could, depending on the processing and settings, be useful in building the user's interests profile.

This need not be limited to information about previous searches. It may also include intentions the user discusses with the agent before acting on them.

**It has not been confirmed that all emails in connected inboxes are automatically copied into Interests.md.** On the contrary, Meta's official guidance explicitly states that partner data is excluded from the Interests Connector. Data available to the agent to execute a task must be distinguished from data shared for personalisation.

Meta also states that certain information from Muse may be used to personalise content and recommendations in linked Meta accounts irrespective of the status of the Interests Connector. Disabling one file may therefore not be the same as disabling every form of personalisation.

## Does Meta use email to train artificial intelligence?

Three different processes need to be distinguished: processing content to perform a task, personalising the user experience and training AI models.

In its announcement of Muse's European availability, Meta makes claims regarding the protection of private messages and their exclusion from AI training. At the same time, separate documentation about how Meta processes information about people who do not use Muse considers circumstances in which messages are sent to or shared with Muse, and the possible use of certain data to improve products and models, depending on settings and applicable rules.

In its data management settings, Meta also describes the ability to control the use of certain Muse interactions for training. We therefore cannot equate ordinary private messages between two people with data one of them shares directly with an AI agent.

The available information does not establish that every message in a connected inbox is automatically used for training or advertising. Conversely, the fact that content is not used for training does not mean the agent never processes it: reading and processing data is precisely what enables most of the tasks Muse is designed to perform.

## What does this mean for business correspondence?

Business messages are more than personal conversations. They routinely contain information about other people, confidential data and details of business plans.

Examples include:

* quotations, contracts, negotiating positions and prices;
* financial data, salary information and employee data;
* CVs and applications from prospective employees;
* invoices, personal identification numbers, bank account details and addresses;
* health data, legal correspondence and confidential legal documents;
* customer complaints and information relating to their contracts;
* trade secrets, technical specifications and security findings;
* future corporate acquisitions, investments and cooperation negotiations;
* the identities of journalistic sources and information communicated in confidence.

If an employee connects a work inbox to a personal AI agent without the organisation's approval, the organisation may lose control over which additional systems the data is sent to or processed in. This practice is often called Shadow AI – the use of AI tools outside officially approved business processes.

Business information is particularly difficult to protect once it has been sent outside the organisation. A company may have strict internal policies and use Proton Mail and encryption, but its business associate or customer may receive an ordinary message and use entirely different tools to process their own inbox. The security of business correspondence therefore also depends on agreements, how documents are exchanged and access controls on the recipient's side.

## Is this processing of personal data compliant with the GDPR?

The GDPR does not automatically prohibit the use of AI agents to process email. However, where personal data is involved, organisations must determine the processing purpose, lawful basis, data scope, participants' responsibilities and necessary security measures.

It cannot be assumed that every instance of processing is lawful merely because an inbox owner authorised the technical connection. The inbox owner is not necessarily the data subject of all the information in the messages, and cannot universally consent on behalf of all senders, employees and clients.

| GDPR provision | Question relevant to an AI agent |
|---|---|
| Article 5 | Lawfulness, transparency, purpose limitation and data minimisation |
| Article 6 | Is there an appropriate lawful basis for the particular processing? |
| Article 9 | Are special categories of data, such as health data, involved, and is there a permissible exception for processing them? |
| Articles 13 and 14 | Have people been properly informed, including when data was not collected directly from them? |
| Article 25 | Is the system designed and configured by default to provide appropriate data protection? |
| Article 28 | If the external service acts as a processor, are the necessary contractual terms and safeguards in place? |
| Article 32 | Are technical and organisational security measures appropriate to the risk? |
| Article 35 | Is a data protection impact assessment necessary for processing likely to result in high risk? |
| Articles 44–49 | If data is transferred outside the EEA, on what basis and with what safeguards? |

Consent is not the only lawful basis provided under the GDPR. If an entity relies on legitimate interests, it must establish the existence of a legitimate interest, the necessity of the processing and the balance between that interest and the rights and reasonable expectations of affected individuals. In Opinion 28/2024 on AI models, the European Data Protection Board emphasises the importance of a case-specific assessment.

In practice, it is necessary to determine whether the provider of an AI service acts as a processor on the organisation's instructions or determines the purposes and means of particular processing operations itself. Roles depend on the specific product, agreement and manner of processing, not simply the name of the service.

For instance, if a lawyer uses an AI assistant to sort messages, the fact that the agent saves time does not remove obligations relating to personal data protection or professional confidentiality. An individual's personal or household use may fall outside parts of the GDPR's scope under the household exemption, but that exemption does not automatically relieve the commercial service provider of its own obligations.

These questions do not constitute a final regulatory ruling that Muse is unlawful. They illustrate what needs to be assessed for each specific use and processing operation.

## Additional security risk: manipulation of AI agents

AI agents that read messages and documents from external sources encounter an issue known as prompt injection. This occurs when untrusted content attempts to induce the agent to interpret it as an instruction rather than as data to be processed.

Message recipients may encounter malicious content that attempts to alter an agent's behaviour or induce it to perform an unauthorised action. If the agent has access to different services, the complexity and potential harm increase: the agent not only reads text but also has the permissions assigned to it.

Separating content from instructions, narrow permissions, action checks and human approval are important defensive mechanisms. Meta describes the protections it applies, but none should be viewed as an absolute guarantee that manipulation can never occur. Consumentenbond identifies security risks as one of the reasons to avoid Muse temporarily.

## Can we request deletion of our data if we do not use Muse?

Individuals whose personal data is processed by a particular service provider may, subject to the GDPR's conditions, have rights to information, access, rectification, erasure, restriction of processing or objection. The right to erasure is not absolute and may depend on the purpose and lawful basis of the processing.

Meta provides documentation and channels for questions about personal data relating to people who do not use Muse. In practice, someone who suspects their message has been processed may not know which user shared it, whether it was included in a particular task, or whether the content was retained. When handling the exercise of data protection rights, a service provider may need to identify the specific data, with appropriate identity verification.

Disconnecting a connector prevents or restricts future access through that connector according to the service's rules. It is not automatic proof that all previously processed data, copies or derived information have already been deleted, nor a guarantee of anonymity.

{{< support2 >}}

## How can individuals and businesses protect themselves?

* Before connecting an inbox to any AI agent, review the scope of the requested permissions.
* If you use Muse, review linked accounts and connectors and disconnect those you do not need.
* Review **Interests.md**, the Interests Connector, personalisation settings and the settings for using data in training.
* Exchange particularly confidential business documents through suitable protected channels with controlled access.
* With protected Proton messages or PGP, manage passwords and keys properly, bearing in mind that recipients can copy decrypted content.
* Define which AI tools are authorised to process business data in your organisation, and under what conditions.
* Establish rules in contracts and organisational policies for how external associates handle confidential documents, including sharing them with AI services.
* Limit access to work inboxes and other integrations to the smallest scope required for the particular task.
* If unauthorised processing is suspected, preserve relevant evidence and request information from the responsible organisation or service provider.

Users need not give up email simply because AI agents have emerged. But understanding who can process information after a message is sent, and what it means to grant access to an entire inbox rather than one selected message, is becoming more important.

## Our perspective (Metaadvisor)

The Muse case illustrates a new dimension of digital privacy. Until now, we have primarily asked which applications we installed ourselves, which services we granted access to and what data we personally shared.

In the world of AI agents, we must ask another question: who can process the messages we sent to other people?

* Consumentenbond's warning is not a claim that Muse can break into any email inbox. It concerns the risk of other people's data being accessible in an account that is already connected.
* Proton Mail can protect our account and appropriately encrypted communications, but cannot independently control every action a recipient subsequently takes with a readable message.
* Business users need to consider not only the security of an AI service but also the lawful basis, contractual obligations and confidentiality of correspondence.
* **Interests.md** is particularly important because it demonstrates the possibility of organising users' interests and connecting this information to other services and advertising, subject to the rules and limitations published by Meta.
* Access to data for a task, personalisation and model training must be distinguished. They are not the same kind of processing.

AI that assists with planning future purchases, travel or business decisions may gain information about intentions before users act on them. Such data could be highly valuable to an advertising model, making transparency and genuine control especially important.

Consumentenbond's recommendation of 22 December therefore deserves attention even among people who never intended to use Meta Muse.

**The most important question is no longer merely whom we personally authorised to access our data, but also whom the people we communicate with have granted that access.**

**Follow Metaadvisor.eu for independent news and analysis on technology, artificial intelligence, crypto assets and business.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** The findings concern Consumentenbond’s warning and the available documentation. Neither intrusion into an arbitrary email account nor the general unlawfulness of Muse has been confirmed. The GDPR explanation is not individual legal advice.

<!-- Editorial sources (not displayed in the article):
https://www.consumentenbond.nl/acties-claims/nieuws/2026/ai-hulpje-muse-heeft-serieuze-gebreken
https://www.consumentenbond.nl/nieuws/2026/consumentenbond-raadt-gebruik-ai-agent-muse-af
https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/
https://www.meta.com/help/superintelligence/1047255454427887/
https://www.meta.com/help/superintelligence/2225571704857152/
https://www.meta.com/help/superintelligence/4532990443643263/
https://www.meta.com/en-gb/help/superintelligence/1687253048996149/
https://proton.me/support/what-is-encrypted-within-protonmail
https://proton.me/support/password-protected-emails
https://proton.me/support/how-to-use-pgp
https://eur-lex.europa.eu/eli/reg/2016/679/oj
https://www.edpb.europa.eu/system/files/documents/2024-12/edpb_opinion_202428_ai-models_en.pdf
-->
