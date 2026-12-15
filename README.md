# Threat-Informed API Security Validation Playbook

A structured, risk-driven approach to bridging the gap between threat modelling and practical API security testing.

## Project Overview

Threat modelling and penetration testing are often performed as separate activities, resulting in security findings that lack architectural context.

This project develops and demonstrates a structured playbook that translates application-specific threats into prioritised security tests, maintaining traceability between identified threats, expected security controls, observed evidence and remediation recommendations.

The methodology was demonstrated using OWASP crAPI (Completely Ridiculous API), a deliberately vulnerable application deployed within a controlled local environment.

## Methodology

The playbook follows six stages:

1. Application reconnaissance
2. Architecture and data flow modelling
3. STRIDE-based threat identification
4. Likelihood–impact risk prioritisation
5. Targeted security validation
6. Evidence-based reporting and remediation

## Key Outcomes

| Metric | Result |
|---|---:|
| Identified threats | 12 |
| Critical-risk threats | 5 |
| High-risk threats | 4 |
| Medium-risk threats | 3 |
| Executed test cases | 10 |
| Confirmed security weaknesses | 9 |
| Security controls successfully upheld during testing | 1 |
| Threats not independently tested | 2 |

The assessment covered multiple security failure classes, including authentication, object-level and function-level authorisation, JWT validation, sensitive property exposure, tampering, injection and denial of service.

## Tools and Frameworks

- STRIDE Threat Modelling
- OWASP API Security Top 10 (2023)
- Data Flow Diagrams (Level 0 and Level 1)
- Likelihood–Impact Risk Assessment
- OWASP crAPI
- Docker
- Burp Suite
- JWT Tool
- Chrome DevTools

## Project Documentation

The project was developed through progressive academic milestones, from initial project planning to methodology development and practical security validation.

| Milestone | Description |
|---|---|
| Milestone A | Initial learning contract outlining the proposed project, learning objectives and estimated weekly deliverables. |
| [Milestone B](./Milestone%20B/) | Methodology development, architectural threat modelling, risk prioritisation and initial security validation. |
| [Milestone C](./Milestone%20C/) | Final playbook, practical security validation, consolidated findings, test evidence and methodology evaluation. |

**Note:** Milestone A has not been included as it was a formal learning contract submitted to the university. Milestone D was a recorded project demonstration. This repository focuses on the substantive technical deliverables from Milestones B and C.

## Project Contribution

The primary contribution is a structured security validation methodology rather than a collection of individual vulnerability findings.

The playbook connects architectural security assumptions with practical testing outcomes, supporting risk-driven test selection, evidence-based reporting and informed remediation decisions.

## Limitations and Future Work

- The methodology was demonstrated against a single application.
- Comparative improvements in testing efficiency and coverage have not been empirically established.
- Further validation against different API architectures is required.
- Selected findings require source-level analysis to establish their precise root causes.

## Academic Context

Developed as part of Cybersecurity Challenge Studio (Industry Stream), Master of Cybersecurity, University of Technology Sydney, 2026.

All security testing was conducted against an intentionally vulnerable application within a controlled local environment.
