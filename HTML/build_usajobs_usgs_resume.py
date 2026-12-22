"""Generate a USAJOBS-compliant 2-page resume for USGS 1560 Data Scientist."""
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

OUTPUT_DIR = Path(__file__).parent / "public"
DOCX_PATH = OUTPUT_DIR / "Jonathan_Witcoski_Resume_USAJOBS_USGS_1560_2026.docx"
PDF_PATH = OUTPUT_DIR / "Jonathan_Witcoski_Resume_USAJOBS_USGS_1560_2026.pdf"


def set_run_font(run, size=10, bold=False, italic=False):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic


def add_section_header(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text.upper())
    set_run_font(run, size=11, bold=True)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "4")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "666666")
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_body(doc, text, bold=False, italic=False, space_after=2):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    set_run_font(run, bold=bold, italic=italic)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.left_indent = Inches(0.15)
    p.paragraph_format.first_line_indent = Inches(-0.15)
    run = p.add_run(text)
    set_run_font(run)
    return p


def add_job_block(doc, title, meta_lines, bullets):
    add_body(doc, title, bold=True, space_after=1)
    for line in meta_lines:
        add_body(doc, line, space_after=1)
    for bullet in bullets:
        add_bullet(doc, bullet)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(0)
    spacer.paragraph_format.line_spacing = 1.0


def build_document():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.5)
    section.bottom_margin = Inches(0.5)
    section.left_margin = Inches(0.5)
    section.right_margin = Inches(0.5)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10)

    name = doc.add_paragraph()
    name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    name.paragraph_format.space_after = Pt(2)
    run = name.add_run("JONATHAN WITCOSKI")
    set_run_font(run, size=14, bold=True)

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact.paragraph_format.space_after = Pt(2)
    run = contact.add_run(
        "Email: jwitcoski@gmail.com | Phone: (570) 582-3933\n"
        "Washington, DC metropolitan area (Reston, Virginia) | Citizenship: United States"
    )
    set_run_font(run, size=10)

    add_section_header(doc, "Summary of Qualifications")
    add_body(
        doc,
        "Data manager and Geographic Information Systems (GIS) specialist with more than 15 years managing "
        "scientific and operational datasets, databases, and records for federal agencies. Experience covers "
        "information management, database administration, data management, records stewardship, and data analysis. "
        "Current U.S. Postal Inspection Service (USPIS) work includes ArcGIS Enterprise and Portal repository "
        "administration, Databricks and Structured Query Language (SQL) workflows, dataset documentation, and "
        "analysis of large geospatial datasets. Prior federal work includes Centers for Disease Control and "
        "Prevention (CDC) surveillance data systems and U.S. Census Bureau geography production.",
        space_after=2,
    )

    add_section_header(doc, "Work Experience")

    add_job_block(
        doc,
        "Geospatial Engineer",
        [
            "Employer: INCATech (U.S. Postal Inspection Service; Esri subcontract) | Location: Merrifield, Virginia",
            "Dates: 07/2026 – Present | Hours per week: 40 | Supervisor: Available upon request | May contact: Yes",
        ],
        [
            "Administer USPIS data repositories and databases in ArcGIS Enterprise, Portal, and Databricks, including the 11.5 to 12.1 server upgrade, test Web Adaptor repair, Portal account administration, and restoration of user content and records.",
            "Draft data management procedures and Python checks that require users to name, share, and tag Portal datasets, maps, and applications correctly, and advise investigators on loading, documenting, and sharing case data.",
            "Build Databricks and Python workflows that reverse-geocoded more than 300,000 ZIP-11 codes, assigned ZIP-11 to 7,997 absentee-ballot locations, and queried Global Positioning System (GPS) datasets by area and time window.",
            "Analyze and publish investigative datasets through dashboards and Portal layers with standardized date fields and ZIP filters, and train 30 to 60 staff per session on geocoding, data loading, analysis, and sharing.",
        ],
    )

    add_job_block(
        doc,
        "Geographer",
        [
            "Employer: DRT Strategies (Centers for Disease Control and Prevention) | Location: Remote",
            "Dates: 09/2024 – 07/2026 | Hours per week: 40 | Supervisor: Available upon request | May contact: Yes",
        ],
        [
            "Manage CDC surveillance databases in SQL Server and PostgreSQL/PostGIS and maintain Python/SQL extract-transform-load (ETL) pipelines for recurring geospatial updates.",
            "Produce documented PMTiles and GeoParquet datasets that feed dashboards and web maps used for public health analysis.",
            "Advise CDC teams on enterprise GIS data standards, automation, documentation, and long-term maintenance of research and surveillance datasets.",
        ],
    )

    add_job_block(
        doc,
        "Geographer",
        [
            "Employer: U.S. Department of Health and Human Services, Centers for Disease Control and Prevention | Location: Remote",
            "Dates: 03/2022 – 09/2024 | Hours per week: 40 | Series/Grade: 0150 / GS-12",
            "Supervisor: Available upon request | May contact: Yes",
        ],
        [
            "Managed CDC surveillance datasets, databases, and web mapping products used to organize, analyze, publish, and share public health information.",
            "Built SQL Server and PostgreSQL/PostGIS databases and Python/R workflows that documented, updated, and preserved recurring geospatial data products.",
        ],
    )

    add_job_block(
        doc,
        "Founder",
        [
            "Employer: Vector Scope AI LLC | Location: Remote",
            "Dates: 10/2025 – Present | Hours per week: 15 | Supervisor: Self | May contact: Yes",
        ],
        [
            "Maintain Global Ski Atlas GeoParquet datasets and a DynamoDB database of rider answers used to verify AI resort facts, passes, and essays.",
            "Host a multiplayer ski game on a home server and operate the public atlas, wiki, and playable 3D resort scenes.",
        ],
    )

    add_job_block(
        doc,
        "GIS Data Engineer and Scrum Master",
        [
            "Employer: Saicon (National Grid) | Location: Remote",
            "Dates: 05/2021 – 03/2022 | Hours per week: 40 | Supervisor: Available upon request | May contact: Yes",
        ],
        [
            "Migrated large utility GIS datasets to Azure-hosted ArcGIS Enterprise using Python and SQL, with spatial data quality checks and documented conversion procedures.",
            "Coordinated data stewardship across migration milestones so source records remained complete, consistent, and usable after transfer.",
        ],
    )

    add_job_block(
        doc,
        "Geographer",
        [
            "Employer: U.S. Department of Commerce, U.S. Census Bureau | Location: Suitland, Maryland",
            "Dates: 11/2016 – 03/2021 | Hours per week: 40 | Series/Grade: Available upon request",
            "Supervisor: Available upon request | May contact: Yes",
        ],
        [
            "Managed national census geography datasets in Oracle, including inventory, quality control, topology checks, and production records for tracts, block groups, counties, and boundaries.",
            "Developed Python and ArcGIS API workflows that documented and automated spatial processing across large national datasets.",
        ],
    )

    add_job_block(
        doc,
        "GIS Systems Administrator and Software Engineer",
        [
            "Employer: C2 Solutions Group Inc. | Location: Reston, Virginia",
            "Dates: 05/2014 – 11/2016 | Hours per week: 40 | Supervisor: Available upon request | May contact: Yes",
        ],
        [
            "Administered ArcGIS Server, Portal, and SQL Server databases for federal clients, including installation, configuration, backups, and user access.",
            "Built secure web mapping applications used by hundreds of concurrent users to retrieve and share geospatial records.",
        ],
    )

    add_job_block(
        doc,
        "Geospatial Analyst",
        [
            "Employer: Booz Allen Hamilton (Department of Homeland Security) | Location: Philadelphia, Pennsylvania and Arlington, Virginia",
            "Dates: 10/2009 – 05/2014 | Hours per week: 40 | Supervisor: Available upon request | May contact: Yes",
        ],
        [
            "Analyzed spatial datasets and produced maps and web GIS products for DHS disaster response and situational awareness.",
            "Organized operational geospatial information so decision makers could retrieve current records during exercises and disaster events.",
        ],
    )

    add_job_block(
        doc,
        "Earlier GIS Roles (2007 – 2009)",
        [
            "Employer: Tyco Telecommunications; WDG Location Consulting; Philmont Scout Ranch",
            "Dates: 05/2007 – 05/2009 | Hours per week: 40 (full-time and seasonal roles)",
            "Supervisor: Available upon request | May contact: Yes",
        ],
        [
            "Built spatial databases, analyzed location datasets, and supported field GIS data collection.",
        ],
    )

    add_section_header(doc, "Education")
    add_body(doc, "Master of Science, Geography | University of Tennessee, Knoxville | 05/2007", space_after=1)
    add_body(
        doc,
        "Bachelor of Arts, Geography and Anthropology; Minor in Geographic Information Systems | Pennsylvania State University | 05/2005",
        space_after=2,
    )

    add_section_header(doc, "Certifications")
    add_body(doc, "AWS Certified Cloud Practitioner | Amazon Web Services | 03/2021", space_after=2)

    add_section_header(doc, "Technical Skills")
    add_body(
        doc,
        "Information management, database administration, data management, records stewardship, data analysis, "
        "ArcGIS Enterprise, ArcGIS Online, ArcGIS Pro, Python, R, SQL, SQL Server, PostgreSQL/PostGIS, Oracle, "
        "Databricks, DynamoDB, metadata, ETL, GeoParquet, PMTiles, REST APIs, Qlik, Power BI, AWS, Azure",
        space_after=0,
    )

    doc.save(DOCX_PATH)
    return DOCX_PATH


def export_pdf(docx_path: Path, pdf_path: Path) -> int:
    import win32com.client

    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    try:
        document = word.Documents.Open(str(docx_path.resolve()))
        pages = document.ComputeStatistics(2)
        document.SaveAs(str(pdf_path.resolve()), FileFormat=17)
        document.Close(False)
        return pages
    finally:
        word.Quit()


def main():
    docx_path = build_document()
    print(f"Saved Word: {docx_path}")

    try:
        pages = export_pdf(docx_path, PDF_PATH)
        print(f"Saved PDF: {PDF_PATH} ({pages} page(s))")
        if pages > 2:
            print("WARNING: Resume exceeds 2 pages. Trim content before uploading to USAJOBS.")
    except Exception as exc:
        print(f"PDF export skipped: {exc}")
        print("Open the Word file and save as PDF before uploading to USAJOBS.")


if __name__ == "__main__":
    main()
