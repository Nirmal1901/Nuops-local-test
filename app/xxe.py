"""
XML parsing helpers.

VULN (python:S2755 - XXE / XML external entity injection):
Parsing untrusted XML without disabling external entity resolution allows
attackers to read local files or trigger SSRF via crafted DOCTYPE/ENTITY.
"""

import xml.etree.ElementTree as ET


def parse_user_xml(xml_string: str):
    # VULNERABLE: default parser resolves external entities.
    root = ET.fromstring(xml_string)
    return {child.tag: child.text for child in root}
