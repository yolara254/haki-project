# Custodial digital access and kiosk feasibility

**Focus:** Nairobi Industrial Area Prison, Kenya.

YOLARA is assessing how HAKI's digital legal-assistance platform could be made accessible to people in custody through a controlled kiosk. The aim is to explore a practical way for users to request legal assistance, submit relevant documents and engage with the legal-assistance process in a restricted custodial environment.

## 1. Purpose and problem

People in custody may face practical barriers when seeking legal assistance or sharing documents with an advocate. A controlled digital access point could provide a structured way to submit a request and relevant case material without requiring unrestricted access to the internet or a personal device.

The feasibility work will examine whether this model can operate safely, confidentially and reliably within the procedures and physical conditions of Nairobi Industrial Area Prison.

## 2. Proposed kiosk model

The proposed model is a managed computer with a touchscreen, restricted browser access and controlled document-scanning capability. It would provide access to HAKI's legal-assistance service while limiting access to unrelated websites, applications and device functions.

The kiosk is intended to provide access to HAKI's existing digital platform. It is not a separate legal service and does not make legal decisions.

## 3. User journey

The proposed user journey is:

1. **Access HAKI:** The person uses the restricted kiosk interface to access the HAKI service.
2. **Submit a request:** The person provides the information needed to request legal assistance.
3. **Scan supporting documents:** Where relevant, the person uses the connected scanner to submit case documents through the controlled workflow.
4. **Submit to HAKI:** The request and documents are associated with the relevant case workflow for authorised handling.
5. **Advocate review:** An authorised advocate reviews the submitted information and determines the appropriate legal response.
6. **End the session:** The kiosk session is securely terminated so that the next user cannot access the previous user's account or information.

The exact access, identity-verification and communication procedures would be agreed with the relevant prison authorities before testing.

## 4. Technical components

The feasibility model considers the following components:

- **Managed kiosk device:** A Windows device configured for restricted use.
- **Restricted browser:** Access limited to the HAKI service, with unrelated browsing and device functions restricted.
- **Touchscreen interface:** A simple interface designed for use without a personal computer or phone.
- **Document scanner:** A connected scanner for capturing and submitting relevant case documents.
- **HAKI platform:** The existing digital legal-assistance and case-management service, including its authorised case and document workflows.
- **Session controls:** Restricted sessions, inactivity handling, sign-out and secure session teardown.
- **Network connection:** A controlled and sufficiently reliable connection to the HAKI service.
- **Technical support:** Maintenance arrangements for the device, scanner, browser and network connection.

## 5. Privacy and confidentiality

A custodial kiosk must protect the confidentiality of legal-assistance requests and case information. The feasibility assessment will consider:

- Preventing one user from accessing another user's account, documents or session data.
- Restricting access to HAKI and the functions needed for the service.
- Protecting scanned documents during submission and storage.
- Clearing session data and ending authenticated access when a session closes or times out.
- Limiting unauthorised observation of information displayed on screen.
- Defining who may access the kiosk, under what conditions and for what purposes.
- Establishing appropriate data-protection responsibilities, retention, deletion and incident-response procedures.

Physical supervision and institutional security procedures must be considered alongside digital controls so that access arrangements do not compromise the confidentiality of legal assistance.

## 6. Feasibility testing

A controlled feasibility test should establish whether the kiosk model is practical and safe to use in the intended environment. The assessment should cover:

| Area | What the test should establish |
|---|---|
| Access and usability | Whether users can navigate the service and submit a request. |
| Document scanning | Whether documents can be scanned clearly and submitted to the correct case workflow. |
| Session security | Whether sessions remain isolated and terminate reliably. |
| Confidentiality | Whether screens, documents and user information are adequately protected from unauthorised access or observation. |
| Connectivity | Whether the network supports reliable access and document submission. |
| Device restrictions | Whether users can access only the intended service and functions. |
| Operational support | Whether staff, maintenance and technical support arrangements are workable. |

Findings from the test should identify practical problems, required changes and whether the model is suitable for a further pilot.

## 7. Relationship to HAKI's AI development

The kiosk provides a potential access route to HAKI's legal-assistance and case-management platform. AI-assisted document reading, OCR, information extraction, pseudonymisation and case analysis are separate capabilities under development.

Kiosk access does not depend on those AI capabilities. Any future use of AI-assisted document intelligence with material submitted through a custodial kiosk would require its own assessment of confidentiality, authorisation, data handling and human oversight.

## 8. Institutional engagement and next steps

The feasibility work focuses on Nairobi Industrial Area Prison. Progression to a test requires agreement with the relevant prison authorities on the testing scope, location, access arrangements, operating procedures, supervision, privacy and security requirements, and responsibilities for technical support.

The proposed sequence is:

1. Agree the purpose and scope of the feasibility test with the relevant authorities.
2. Confirm the permitted device, scanner, network and physical arrangements.
3. Review privacy, confidentiality and security controls.
4. Configure and assess the kiosk in a controlled setting.
5. Conduct the authorised test and document findings.
6. Use the findings to determine whether a further pilot is practical and what changes or approvals would be required.

Any pilot or operational deployment would proceed only after the relevant institutional approvals and agreed procedures are in place.
