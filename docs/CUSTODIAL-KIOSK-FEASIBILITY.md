# Custodial digital access and kiosk feasibility
## A core access-to-justice workstream within HAKI

**Focus:** Nairobi Industrial Area Prison, Kenya.

## 1. Purpose and access-to-justice problem

Access to legal assistance depends on more than the existence of advocates or legal rights. People must be able to reach legal support, explain their circumstances, share relevant documents and maintain a practical connection with the legal-assistance process.

For people in custody, access can be particularly difficult. Personal smartphones and unrestricted internet access may not be available. Physical prison visits also require advocates to spend time and money travelling. For grassroots legal-aid organisations with small teams and limited budgets, repeated journeys can take resources away from other client work. Yet people in custody should not be left with fewer ways to seek help simply because reaching them is costly.

A controlled kiosk could provide a structured route to HAKI without requiring unrestricted access to the internet or a personal device. It may allow certain steps — such as requesting legal assistance or submitting permitted documents — to take place through a secure digital channel, while preserving the need for confidential consultations and physical visits where they are necessary.

YOLARA is assessing how HAKI's existing digital legal-assistance platform could be made accessible through a controlled kiosk in a custodial environment. The kiosk is therefore not a standalone hardware experiment: it is a proposed physical access channel into the same platform that connects people seeking assistance with advocates.

## 2. Role of the kiosk within HAKI

The kiosk is intended to support access to HAKI's existing legal-assistance and case-management workflows. Subject to institutional approval and agreed procedures, it could enable a person in custody to:
- Access the authorised HAKI interface.
- Submit a request for legal assistance.
- Provide relevant information about their matter.
- Scan and submit permitted supporting documents.
- Use approved case-related communication or update workflows as they become available and are authorised.

The request and permitted documents would enter the same HAKI case-management environment used by the online service. An authorised advocate would review the information and determine the appropriate legal response.

The kiosk does not provide legal advice, make legal decisions or replace an advocate. It is an access point to the legal-assistance process.

## 3. Proposed user journey

1. **Authorised access:** The person uses the restricted kiosk interface under procedures agreed with the prison authorities.
2. **Access HAKI:** The kiosk opens the approved HAKI service, without unrestricted browsing.
3. **Submit a request:** The person provides the information needed to request legal assistance or follows the permitted process for an existing matter.
4. **Scan supporting documents:** Where permitted, the person uses the connected scanner to submit relevant case documents through the controlled workflow.
5. **Submit to HAKI:** The request and documents are associated with the appropriate case workflow for authorised handling.
6. **Advocate review:** An authorised advocate reviews the submitted information and determines the appropriate legal response.
7. **End the session:** The session is securely terminated so that the next user cannot access the previous user's account, documents or session data.

The exact access, identity-verification, supervision, communication and document-handling procedures must be agreed with the relevant prison authorities before testing.

## 4. Technical architecture and design targets

The feasibility model considers a managed computer with a touchscreen, restricted browser access and controlled document-scanning capability.

### Kiosk environment
- Windows 11 Pro 64-bit managed kiosk environment.
- Restricted browser access limited to the approved HAKI service.
- Controls to restrict unrelated applications, downloads, printing, developer tools and unauthorised system functions.
- Touchscreen interface designed for a clear, simple user journey.
- Controlled network access and appropriate power protection.

### Document scanning
- Epson WorkForce DS-530 II identified as the scanner target.
- A local .NET 8 Windows Scanner Bridge service is part of the proposed architecture to mediate controlled communication between the scanner and HAKI workflow.
- Scanning must be linked to the correct user and case workflow.
- Temporary files and scanner buffers must be handled securely and cleared in accordance with the approved data lifecycle.

### Session security
- Enforce isolated user sessions.
- Apply an inactivity warning and termination process.
- Sign out the authenticated user when a session ends.
- Clear relevant local and session storage.
- Return the browser to the approved entry point.
- Prevent the next user from retrieving previous session data.
- Test unexpected shutdown, browser crash, network interruption and scanner failure conditions.

The device, scanner and service configuration described here are design targets for feasibility and controlled implementation. Their inclusion does not establish that every component has been procured, installed or approved for prison use.

## 5. Privacy, legal confidentiality and physical security

A custodial kiosk must protect the confidentiality of legal-assistance requests and case information. Digital lockdown alone is insufficient; the physical environment and institutional operating model matter.

The feasibility assessment will consider:
- Preventing one user from accessing another user's account, documents or session data.
- Restricting access to HAKI and the functions needed for the approved service.
- Protecting scanned documents during submission, transmission and storage.
- Clearing session data and ending authenticated access when a session closes or times out.
- Limiting unauthorised observation of information displayed on screen.
- Considering the physical placement of the kiosk and the privacy of the user.
- Defining who may access the kiosk, under what conditions and for what purposes.
- Establishing data-protection responsibilities, retention, deletion and incident-response procedures.
- Ensuring that supervision arrangements do not improperly expose confidential legal communications.

Any proposed process must be assessed against applicable law, professional confidentiality obligations and the prison's security requirements.

## 6. Accessibility and operational feasibility

The kiosk must be usable in the actual environment in which it is intended to operate. Assessment should include:
- Clear language and simple navigation.
- Touchscreen usability and readable interface design.
- Support for users with differing levels of digital literacy.
- Accessibility needs and reasonable adjustments.
- Availability and reliability of network connectivity.
- Power continuity and device protection.
- Scanner maintenance, consumables and technical support.
- Procedures for failed submissions, interrupted sessions and user assistance.
- Clear responsibilities for institutional staff and YOLARA support personnel.

## 7. Feasibility testing and evaluation

A controlled feasibility test should establish whether the kiosk model is practical, secure and appropriate in the intended environment. Testing should only take place with the required institutional approvals and agreed procedures.

| Area | What the test should establish |
|---|---|
| Access and usability | Whether intended users can navigate the service and submit a request. |
| Document scanning | Whether documents can be scanned clearly and submitted to the correct case workflow. |
| Session security | Whether sessions remain isolated and terminate reliably under normal and failure conditions. |
| Confidentiality | Whether screens, documents and user information are adequately protected from unauthorised access or observation. |
| Device restrictions | Whether users can access only the intended service and functions. |
| Connectivity and power | Whether the service remains usable under realistic network and power conditions. |
| Accessibility | Whether the interface is understandable and usable by people with different needs and levels of digital literacy. |
| Operational support | Whether staffing, maintenance, incident handling and technical support arrangements are workable. |
| Institutional fit | Whether the proposed operating model is compatible with prison procedures and requirements. |

Findings should identify practical problems, required changes, unresolved risks and whether the model is suitable for a further controlled pilot.

## 8. Institutional engagement and current status

YOLARA's custodial kiosk feasibility work focuses on **Nairobi Industrial Area Prison**. The proposed model is being considered in the context of institutional operating procedures, privacy, confidentiality and security requirements.

**Current status: feasibility and institutional engagement.** This document describes a proposed model and its technical design targets. It does not claim a completed prison pilot, an operational prison service, formal approval for installation or a prison-wide deployment. Any testing or implementation is subject to relevant institutional approvals and agreed procedures.

## 9. Relationship to HAKI's wider mission

The kiosk work is part of HAKI's wider effort to make legal assistance more reachable. It recognises that access is shaped by practical realities: whether a person can communicate with an advocate, whether they can submit documents, and whether the organisations supporting them can sustain repeated travel.

A controlled kiosk may help reduce the need for some physical journeys while making it easier for people in custody to initiate or continue the legal-assistance process. It cannot replace every prison visit or confidential consultation. Its value must be assessed by whether it safely improves access for the people it is intended to serve.

Together, digital access, custodial kiosks and advocate legal intelligence form one model: making legal assistance more reachable, including in custodial settings, and strengthening the professional capacity needed to respond to the information people provide.
