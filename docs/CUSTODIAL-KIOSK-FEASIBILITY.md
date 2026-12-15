# Custodial digital access and kiosk feasibility
## A core access-to-justice workstream within HAKI

**Focus:** Nairobi Industrial Area Remand Prison, Kenya.

## 1. Why this work matters

Access to legal assistance depends on more than the existence of advocates or legal rights. People need a practical way to reach legal support, explain their circumstances, share relevant documents and remain connected to the legal-assistance process.

For people in custody, access is particularly difficult. Personal smartphones and unrestricted internet access are often unavailable. Physical prison visits also require advocates to spend time and money travelling. For grassroots legal-aid organisations with small teams and limited budgets, repeated journeys take resources away from other client work. People in custody deserve meaningful routes to seek help even where physical access is difficult.

YOLARA has started exploring how HAKI kiosks extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility testing has started at **Nairobi Industrial Area Remand Prison**.

The kiosk is an access route into the same HAKI platform. It connects people in custody to legal-assistance intake and document-submission workflows within an institutionally controlled environment.

## 2. Role within HAKI

The kiosk extends HAKI's existing legal-assistance and case-management workflows. The controlled user journey covers:
- Access to the authorised HAKI interface.
- Submission of a legal-assistance request.
- Provision of relevant information about the matter.
- Scanning and submission of permitted supporting documents.
- Approved case-related communication and update workflows as they become available and are authorised.
- Secure termination of the session.

Requests and permitted documents enter the same HAKI case-management environment used by the online service. An authorised advocate reviews the information and determines the appropriate legal response.

The kiosk does not provide legal advice or make legal decisions. It is an access point to the legal-assistance process.

The kiosk complements confidential consultations, physical prison visits and court processes where the matter requires them.

## 3. Kiosk user journey

1. **Authorised access:** The person uses the restricted kiosk interface under procedures agreed with the prison authorities.
2. **Access HAKI:** The kiosk opens the approved HAKI service without unrestricted browsing.
3. **Submit a request:** The person provides the information needed to request legal assistance or follows the approved process for an existing matter.
4. **Scan supporting documents:** Where authorised, the person uses the connected scanner to submit relevant case documents through the controlled workflow.
5. **Submit to HAKI:** The request and documents enter the appropriate case workflow for authorised handling.
6. **Advocate review:** An authorised advocate reviews the submitted information and determines the appropriate legal response.
7. **End the session:** HAKI terminates the session securely so the next user cannot access the previous user's account, documents or session data.

Access, identity-verification, supervision, communication and document-handling procedures are agreed with the relevant prison authorities before testing.

## 4. Technical design and feasibility work

The feasibility model uses a managed computer with a touchscreen, restricted browser access and controlled document-scanning capability.

### Kiosk environment
- Windows 11 Pro 64-bit managed kiosk environment.
- Restricted browser access limited to the approved HAKI service.
- Controls that restrict unrelated applications, downloads, printing, developer tools and unauthorised system functions.
- Touchscreen interface for a clear, accessible user journey.
- Controlled network access and appropriate power protection.

### Document scanning
- Epson WorkForce DS-530 II identified as the scanner target.
- A local .NET 8 Windows Scanner Bridge service mediates controlled communication between the scanner and HAKI workflow.
- Scanning links to the correct user and case workflow.
- Temporary files and scanner buffers are cleared under the approved data lifecycle.

### Session security
- Isolated user sessions.
- Inactivity warning and termination.
- Sign-out of the authenticated user when a session ends.
- Clearing of relevant local and session storage.
- Return of the browser to the approved entry point.
- Protection against retrieval of previous session data by the next user.
- Tests for unexpected shutdown, browser crash, network interruption and scanner failure.

The device, scanner and service configuration remain feasibility design elements. Their inclusion does not represent that every component has been procured, installed or approved for prison use.

## 5. Privacy, legal confidentiality and physical security

A custodial kiosk protects the confidentiality of legal-assistance requests and case information. Digital lockdown alone is insufficient; the physical environment and institutional operating model also matter.

The feasibility assessment covers:
- Prevention of one user accessing another user's account, documents or session data.
- Restriction of access to HAKI and functions required for the approved service.
- Protection of scanned documents during submission, transmission and storage.
- Clearing session data and ending authenticated access when a session closes or times out.
- Limiting unauthorised observation of information displayed on screen.
- Physical placement of the kiosk and privacy of the user.
- Authorised access conditions and permitted purposes.
- Data-protection responsibilities, retention, deletion and incident-response procedures.
- Supervision arrangements that protect confidential legal communications.

The operating model is assessed against applicable law, professional confidentiality obligations and prison security requirements.

## 6. Accessibility and operational readiness

The kiosk user journey is assessed in the actual environment in which it is intended to operate. Assessment covers:
- Clear language and simple navigation.
- Touchscreen usability and readable interface design.
- Support for users with differing levels of digital literacy.
- Accessibility needs and reasonable adjustments.
- Network connectivity and power continuity.
- Device protection and maintenance.
- Scanner maintenance, consumables and technical support.
- Failed submissions, interrupted sessions and user assistance.
- Responsibilities for institutional staff and YOLARA support personnel.

## 7. Feasibility testing and evaluation

Controlled testing establishes whether the kiosk model is practical, secure and appropriate in the intended environment. Testing takes place only with the required institutional approvals and agreed procedures.

| Area | Evaluation focus |
|---|---|
| Access and usability | User ability to navigate the service and submit a request. |
| Document scanning | Scan clarity and correct case association. |
| Session security | Isolation and reliable termination under normal and failure conditions. |
| Confidentiality | Protection of screens, documents and user information from unauthorised access or observation. |
| Device restrictions | Access limited to the approved service and functions. |
| Connectivity and power | Service reliability under realistic network and power conditions. |
| Accessibility | Understandable and usable interface for people with different needs and levels of digital literacy. |
| Operational support | Workability of staffing, maintenance, incident handling and technical support. |
| Institutional fit | Compatibility of the operating model with prison procedures and requirements. |

Findings record practical problems, required changes, unresolved risks and the requirements for any further controlled pilot.

## 8. Institutional engagement and current status

YOLARA's custodial kiosk feasibility work focuses on **Nairobi Industrial Area Remand Prison**.

**Current status: feasibility testing and institutional engagement.** This document describes the work underway and its technical design. It does not claim a completed prison pilot, an operational prison service, formal approval for installation or a prison-wide deployment. Testing and implementation within a custodial facility follow relevant institutional approvals and agreed procedures.

## 9. Relationship to HAKI's wider mission

The kiosk work is part of HAKI's effort to make legal assistance more reachable. Access is shaped by a person's ability to communicate with an advocate, submit documents and remain connected to the legal-assistance process, as well as whether the organisations supporting them have the resources to sustain repeated travel.

A controlled kiosk extends the same digital legal-assistance pathway into a custodial environment. Its value is measured by whether it safely improves access for the people it is intended to serve.

Together, digital access, custodial kiosks and advocate legal intelligence form one model: making legal assistance more reachable and strengthening the professional capacity needed to respond to the information people provide.
