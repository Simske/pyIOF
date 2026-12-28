from pathlib import Path

import pytest
from lxml import etree

import pyiof

from .xml_validator import iof_xml_schema


@pytest.mark.parametrize(
    ("base_object", "example_file_dir"),
    [
        (pyiof.CompetitorList, "competitorlist"),
        (pyiof.OrganisationList, "organisationlist"),
        (pyiof.EventList, "eventlist"),
        (pyiof.ClassList, "classlist"),
        (pyiof.EntryList, "entrylist"),
        (pyiof.CourseData, "coursedata"),
        (pyiof.StartList, "startlist"),
        (pyiof.ResultList, "resultlist"),
        (pyiof.ServiceRequestList, "servicerequestlist"),
        (pyiof.ControlCardList, "controlcardlist"),
    ],
)
def test_parsing_xml(base_object, example_file_dir: str):
    base_path = Path(__file__).parents[0] / "testdata" / example_file_dir
    for path in base_path.iterdir():
        base_object.read_xml(str(path))


@pytest.mark.parametrize(
    ("family", "given"), [("", "Ada"), ("Lovelace", ""), ("", ""), ("Lovelace", "Ada")]
)
def test_person_name_round_trip(family, given):
    name = pyiof.PersonName(family_name=family, given_name=given)
    competitor = pyiof.Competitor(person=pyiof.Person(name=name))
    xml = pyiof.CompetitorList(competitors=[competitor]).to_xml()

    iof_xml_schema.assertValid(etree.fromstring(xml))
    assert pyiof.CompetitorList.from_xml(xml).competitors[0].person.name == name
