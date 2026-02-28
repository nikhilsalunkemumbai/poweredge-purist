# 01-Auditor: PowerEdge Purist Redfish Auditor

This pillar focuses on the `redfish_auditor.py` script, designed for automated auditing of Dell PowerEdge servers using the Redfish API. The primary goal is to assess the current configuration of server components against a defined baseline, providing clear visibility into compliance status.

## Purpose

The `redfish_auditor.py` script enables:
*   Discovery of current system attributes via Redfish.
*   Comparison of observed values against a predefined set of target configurations.
*   Generation of an audit report detailing compliance and discrepancies.
*   Guidance on potential remediation actions without automatic enforcement, ensuring a safer operational posture.

## Structure

This pillar follows the standardized four-stage development lifecycle:

*   **designs/:** Contains the pseudocode and architectural mapping (e.g., Redfish URIs, API logic) for the auditor.
*   **tutorials/:** Provides a step-by-step technical guide for understanding and manually interacting with the Redfish API for audit purposes.
*   **exercises/:** Offers bite-size tasks for users to practice specific components of the auditing process.
*   **redfish_auditor.py:** The final, production-ready automation script for auditing.

## Getting Started

Refer to the `tutorials/` directory for detailed instructions on how to set up your environment and use the `redfish_auditor.py` script.
