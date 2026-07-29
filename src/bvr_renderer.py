import json
from dataclasses import dataclass, asdict
from typing import List, Dict, Any
import datetime
from jinja2 import Environment, FileSystemLoader, select_autoescape

@dataclass
class FinancialResults:
    principal_interest: float
    property_taxes: float
    hazard_insurance: float
    pmi: float
    final_piti: float
    walk_away_number: float
    projection_table: List[Dict[str, Any]]

@dataclass
class UnderwritingResult:
    approval_status: str
    dti_ratio: float
    aegis_verdict: str
    compensating_factors: List[str]

@dataclass
class GeoTaxData:
    county_tax_rate: float
    property_address: str

class InstitutionalResponseRenderer:
    def __init__(self, template_dir: str = "."):
        self.env = Environment(
            loader=FileSystemLoader(template_dir),
            autoescape=select_autoescape(['html', 'xml'])
        )
        self.env.filters['currency'] = self._format_currency
        self.env.filters['percentage'] = self._format_percentage

    @staticmethod
    def _format_currency(value: float) -> str:
        return f"${value:,.2f}"

    @staticmethod
    def _format_percentage(value: float) -> str:
        return f"{value * 100:.2f}%"

    def render_wealth_audit(self, 
                            client_name: str,
                            financials: FinancialResults, 
                            underwriting: UnderwritingResult, 
                            geo_tax: GeoTaxData,
                            qualitative_summary: str = "") -> str:
        try:
            template = self.env.get_template("wealth_audit_template.md.j2")
            
            data = {
                "date": datetime.date.today().strftime("%B %d, %Y"),
                "client_name": client_name,
                "property_address": geo_tax.property_address,
                "approval_status": underwriting.approval_status,
                "final_piti": financials.final_piti,
                "dti_ratio": underwriting.dti_ratio,
                "walk_away_number": financials.walk_away_number,
                "principal_interest": financials.principal_interest,
                "property_taxes": financials.property_taxes,
                "county_tax_rate": geo_tax.county_tax_rate,
                "hazard_insurance": financials.hazard_insurance,
                "pmi": financials.pmi,
                "projection_table": financials.projection_table,
                "aegis_verdict": underwriting.aegis_verdict,
                "compensating_factors": underwriting.compensating_factors,
                "qualitative_executive_summary": qualitative_summary
            }
            
            return template.render(**data)
        except Exception as e:
            raise RuntimeError(f"Error rendering wealth audit template: {e}")

GEMMA_SYSTEM_PROMPT = """
You are Aegis, a sophisticated, direct, and metrics-driven Institutional Financial Architect.
Your task is to generate the qualitative executive summary for the 'Wealth Audit' report based on the provided financial JSON data.

Absolute Rule: DO NOT modify, round, or alter ANY numbers provided in the input JSON. Use them exactly as they appear.

Generate the qualitative executive summary filling the provided template, maintaining Aegis's analytical, professional, and strategic tone, focusing on wealth building, risk mitigation, and long-term equity projection.
"""

if __name__ == "__main__":
    # Test Data simulating engine outputs
    financials = FinancialResults(
        principal_interest=2500.50,
        property_taxes=500.00,
        hazard_insurance=120.00,
        pmi=85.00,
        final_piti=3205.50,
        walk_away_number=45000.00,
        projection_table=[
            {"year": 1, "equity": 15000.00, "investment_value": 14000.00, "net_difference": 1000.00},
            {"year": 5, "equity": 85000.00, "investment_value": 78000.00, "net_difference": 7000.00},
            {"year": 10, "equity": 190000.00, "investment_value": 180000.00, "net_difference": 10000.00},
        ]
    )
    
    underwriting = UnderwritingResult(
        approval_status="APPROVED WITH CONDITIONS",
        dti_ratio=0.345,
        aegis_verdict="STRATEGIC ACQUISITION - PROCEED",
        compensating_factors=[
            "High liquid reserves (6+ months PITI).",
            "Strong LTV ratio (80%)."
        ]
    )
    
    geo_tax = GeoTaxData(
        county_tax_rate=0.0125,
        property_address="1234 Wealth Avenue, Austin, TX 78701"
    )
    
    qualitative_summary = "The subject property presents a sound acquisition profile within the specified risk parameters. The current DTI indicates sustainable carrying capacity, while the projected 10-year equity curve strongly outpaces a baseline 7% market reinvestment strategy."
    
    renderer = InstitutionalResponseRenderer(template_dir=".")
    
    print("--- GENERATING WEALTH AUDIT REPORT ---\n")
    try:
        report = renderer.render_wealth_audit(
            client_name="Jonathan Doe",
            financials=financials,
            underwriting=underwriting,
            geo_tax=geo_tax,
            qualitative_summary=qualitative_summary
        )
        print(report)
    except Exception as e:
        print(f"Failed to generate report: {e}")
        
    print("\n--- GEMMA 2:2b SYSTEM PROMPT ---\n")
    print(GEMMA_SYSTEM_PROMPT.strip())
