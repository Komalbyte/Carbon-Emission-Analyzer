"""
Report Generator for Carbon Emission Analyzer
Generates reports in PDF and CSV formats.
"""

import csv
import json
from datetime import datetime
from typing import Dict, Any, List, Optional
import os
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT


class ReportGenerator:
    """Class for generating analysis reports in various formats."""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles for the report."""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.darkgreen
        ))
        
        # Section header style
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=16,
            spaceAfter=12,
            spaceBefore=20,
            textColor=colors.darkblue
        ))
        
        # Subsection header style
        self.styles.add(ParagraphStyle(
            name='SubsectionHeader',
            parent=self.styles['Heading3'],
            fontSize=14,
            spaceAfter=8,
            spaceBefore=12,
            textColor=colors.darkred
        ))
        
        # Code style
        self.styles.add(ParagraphStyle(
            name='CodeStyle',
            parent=self.styles['Normal'],
            fontName='Courier',
            fontSize=9,
            leftIndent=20,
            rightIndent=20,
            backColor=colors.lightgrey
        ))
    
    def generate_pdf_report(
        self, 
        analysis_results: Dict[str, Any], 
        output_path: str = "carbon_analysis_report.pdf"
    ) -> str:
        """
        Generate a comprehensive PDF report.
        
        Args:
            analysis_results (Dict): Analysis results
            output_path (str): Output file path
            
        Returns:
            str: Path to generated PDF file
        """
        try:
            doc = SimpleDocTemplate(output_path, pagesize=A4)
            story = []
            
            # Title page
            story.extend(self._create_title_page(analysis_results))
            
            # Executive summary
            story.extend(self._create_executive_summary(analysis_results))
            
            # Detailed analysis
            story.extend(self._create_detailed_analysis(analysis_results))
            
            # Optimization recommendations
            story.extend(self._create_optimization_recommendations(analysis_results))
            
            # Carbon emissions analysis
            story.extend(self._create_emissions_analysis(analysis_results))
            
            # Code examples
            story.extend(self._create_code_examples(analysis_results))
            
            # Build PDF
            doc.build(story)
            
            return output_path
            
        except Exception as e:
            raise Exception(f"Failed to generate PDF report: {str(e)}")
    
    def _create_title_page(self, analysis_results: Dict[str, Any]) -> List:
        """Create the title page of the report."""
        elements = []
        
        # Main title
        title = Paragraph(
            "🌱 Carbon Emission Analysis Report",
            self.styles['CustomTitle']
        )
        elements.append(title)
        
        elements.append(Spacer(1, 30))
        
        # Subtitle
        subtitle = Paragraph(
            "Code Performance and Environmental Impact Analysis",
            self.styles['Normal']
        )
        elements.append(subtitle)
        
        elements.append(Spacer(1, 40))
        
        # Report metadata
        metadata = [
            ["Report Generated:", datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
            ["Analysis Date:", datetime.now().strftime("%Y-%m-%d")],
            ["Tool Version:", "Carbon Emission Analyzer v1.0"],
            ["Analysis Type:", "Python Code Performance & Emissions"]
        ]
        
        metadata_table = Table(metadata, colWidths=[2*inch, 3*inch])
        metadata_table.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 12),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        
        elements.append(metadata_table)
        
        elements.append(Spacer(1, 40))
        
        # Summary metrics
        if "optimization_score" in analysis_results:
            score = analysis_results["optimization_score"]
            score_text = f"Overall Optimization Score: {score}/100"
            score_para = Paragraph(score_text, self.styles['SectionHeader'])
            elements.append(score_para)
        
        return elements
    
    def _create_executive_summary(self, analysis_results: Dict[str, Any]) -> List:
        """Create the executive summary section."""
        elements = []
        
        # Section header
        header = Paragraph("Executive Summary", self.styles['SectionHeader'])
        elements.append(header)
        
        # Summary text
        summary_text = """
        This report presents a comprehensive analysis of the provided Python code, 
        examining its performance characteristics, carbon emissions impact, and 
        optimization potential. The analysis combines static code analysis with 
        dynamic performance profiling to provide actionable insights for improving 
        both code efficiency and environmental sustainability.
        """
        summary_para = Paragraph(summary_text, self.styles['Normal'])
        elements.append(summary_para)
        
        elements.append(Spacer(1, 12))
        
        # Key findings table
        key_findings = []
        
        if "optimization_score" in analysis_results:
            score = analysis_results["optimization_score"]
            if score >= 80:
                status = "🟢 Excellent"
            elif score >= 60:
                status = "🟡 Good"
            elif score >= 40:
                status = "🟠 Fair"
            else:
                status = "🔴 Poor"
            
            key_findings.append(["Optimization Score", f"{score}/100", status])
        
        if "estimated_emissions_multiplier" in analysis_results:
            multiplier = analysis_results["estimated_emissions_multiplier"]
            key_findings.append(["Emissions Multiplier", f"{multiplier}x", "Impact"])
        
        if "code_metrics" in analysis_results:
            metrics = analysis_results["code_metrics"]
            if "loop_count" in metrics:
                key_findings.append(["Loop Count", str(metrics["loop_count"]), "Complexity"])
            if "nested_loop_depth" in metrics:
                key_findings.append(["Max Nesting Depth", str(metrics["nested_loop_depth"]), "Complexity"])
        
        if key_findings:
            findings_table = Table(key_findings, colWidths=[2*inch, 1.5*inch, 1.5*inch])
            findings_table.setStyle(TableStyle([
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ]))
            
            elements.append(findings_table)
        
        return elements
    
    def _create_detailed_analysis(self, analysis_results: Dict[str, Any]) -> List:
        """Create the detailed analysis section."""
        elements = []
        
        # Section header
        header = Paragraph("Detailed Code Analysis", self.styles['SectionHeader'])
        elements.append(header)
        
        # Code metrics
        if "code_metrics" in analysis_results:
            metrics = analysis_results["code_metrics"]
            metrics_header = Paragraph("Code Structure Metrics", self.styles['SubsectionHeader'])
            elements.append(metrics_header)
            
            metrics_data = []
            for key, value in metrics.items():
                if isinstance(value, (int, float)):
                    metrics_data.append([key.replace('_', ' ').title(), str(value)])
            
            if metrics_data:
                metrics_table = Table(metrics_data, colWidths=[2.5*inch, 1.5*inch])
                metrics_table.setStyle(TableStyle([
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                    ('FONTSIZE', (0, 0), (-1, -1), 10),
                    ('GRID', (0, 0), (-1, -1), 1, colors.lightgrey),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
                ]))
                
                elements.append(metrics_table)
                elements.append(Spacer(1, 12))
        
        # Pattern analysis
        if "pattern_analysis" in analysis_results:
            patterns = analysis_results["pattern_analysis"]
            patterns_header = Paragraph("Detected Patterns", self.styles['SubsectionHeader'])
            elements.append(patterns_header)
            
            patterns_data = []
            for pattern, detected in patterns.items():
                if isinstance(detected, bool):
                    status = "✅ Detected" if detected else "❌ Not Detected"
                    patterns_data.append([pattern.replace('_', ' ').title(), status])
            
            if patterns_data:
                patterns_table = Table(patterns_data, colWidths=[2.5*inch, 1.5*inch])
                patterns_table.setStyle(TableStyle([
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                    ('FONTSIZE', (0, 0), (-1, -1), 10),
                    ('GRID', (0, 0), (-1, -1), 1, colors.lightgrey),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
                ]))
                
                elements.append(patterns_table)
        
        return elements
    
    def _create_optimization_recommendations(self, analysis_results: Dict[str, Any]) -> List:
        """Create the optimization recommendations section."""
        elements = []
        
        # Section header
        header = Paragraph("Optimization Recommendations", self.styles['SectionHeader'])
        elements.append(header)
        
        # Get optimization analysis
        if "optimization_analysis" in analysis_results:
            opt_analysis = analysis_results["optimization_analysis"]
            
            # Overall potential
            if "overall_potential" in opt_analysis:
                potential_text = f"Overall Optimization Potential: {opt_analysis['overall_potential']}"
                potential_para = Paragraph(potential_text, self.styles['SubsectionHeader'])
                elements.append(potential_para)
                
                if "estimated_emissions_reduction" in opt_analysis:
                    reduction_text = f"Estimated Emissions Reduction: {opt_analysis['estimated_emissions_reduction']}%"
                    reduction_para = Paragraph(reduction_text, self.styles['Normal'])
                    elements.append(reduction_para)
                
                elements.append(Spacer(1, 12))
            
            # Priority areas
            if "priority_areas" in opt_analysis:
                priority_header = Paragraph("Priority Optimization Areas", self.styles['SubsectionHeader'])
                elements.append(priority_header)
                
                for area in opt_analysis["priority_areas"]:
                    area_title = Paragraph(f"• {area['pattern'].replace('_', ' ').title()}", self.styles['Normal'])
                    elements.append(area_title)
                    
                    area_desc = Paragraph(f"  {area['description']}", self.styles['Normal'])
                    elements.append(area_desc)
                    
                    area_impact = Paragraph(f"  Impact: {area['impact']}", self.styles['Normal'])
                    elements.append(area_impact)
                    
                    elements.append(Spacer(1, 6))
            
            # Quick wins
            if "quick_wins" in opt_analysis and opt_analysis["quick_wins"]:
                quick_wins_header = Paragraph("Quick Wins (Easy to Implement)", self.styles['SubsectionHeader'])
                elements.append(quick_wins_header)
                
                for win in opt_analysis["quick_wins"]:
                    win_text = f"• {win['pattern'].replace('_', ' ').title()}: {win['emissions_reduction']}"
                    win_para = Paragraph(win_text, self.styles['Normal'])
                    elements.append(win_para)
        
        return elements
    
    def _create_emissions_analysis(self, analysis_results: Dict[str, Any]) -> List:
        """Create the carbon emissions analysis section."""
        elements = []
        
        # Section header
        header = Paragraph("Carbon Emissions Analysis", self.styles['SectionHeader'])
        elements.append(header)
        
        # Emissions multiplier
        if "estimated_emissions_multiplier" in analysis_results:
            multiplier = analysis_results["estimated_emissions_multiplier"]
            multiplier_text = f"Estimated Emissions Multiplier: {multiplier}x baseline"
            multiplier_para = Paragraph(multiplier_text, self.styles['Normal'])
            elements.append(multiplier_para)
            
            elements.append(Spacer(1, 12))
        
        # Performance metrics
        if "profiling_results" in analysis_results:
            profiling = analysis_results["profiling_results"]
            if "profiling" in profiling:
                perf_metrics = profiling["profiling"]
                
                perf_header = Paragraph("Performance Metrics", self.styles['SubsectionHeader'])
                elements.append(perf_header)
                
                perf_data = []
                if "execution_time" in perf_metrics:
                    perf_data.append(["Execution Time", f"{perf_metrics['execution_time']:.4f} seconds"])
                if "cpu_usage_percent" in perf_metrics:
                    perf_data.append(["CPU Usage", f"{perf_metrics['cpu_usage_percent']:.2f}%"])
                if "memory_usage_mb" in perf_metrics:
                    perf_data.append(["Memory Usage", f"{perf_metrics['memory_usage_mb']:.2f} MB"])
                
                if perf_data:
                    perf_table = Table(perf_data, colWidths=[2.5*inch, 1.5*inch])
                    perf_table.setStyle(TableStyle([
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                        ('FONTSIZE', (0, 0), (-1, -1), 10),
                        ('GRID', (0, 0), (-1, -1), 1, colors.lightgrey),
                        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
                    ]))
                    
                    elements.append(perf_table)
        
        return elements
    
    def _create_code_examples(self, analysis_results: Dict[str, Any]) -> List:
        """Create the code examples section."""
        elements = []
        
        # Section header
        header = Paragraph("Code Examples & Optimizations", self.styles['SectionHeader'])
        elements.append(header)
        
        # Get optimization analysis for code examples
        if "optimization_analysis" in analysis_results:
            opt_analysis = analysis_results["optimization_analysis"]
            
            if "code_examples" in opt_analysis:
                examples = opt_analysis["code_examples"]
                
                for pattern_name, example in examples.items():
                    pattern_header = Paragraph(
                        f"{pattern_name.replace('_', ' ').title()} Optimization", 
                        self.styles['SubsectionHeader']
                    )
                    elements.append(pattern_header)
                    
                    # Before code
                    if "before" in example:
                        before_header = Paragraph("Before (Inefficient):", self.styles['Normal'])
                        elements.append(before_header)
                        
                        before_code = Paragraph(example["before"], self.styles['CodeStyle'])
                        elements.append(before_code)
                        
                        elements.append(Spacer(1, 8))
                    
                    # After code
                    if "after" in example:
                        after_header = Paragraph("After (Optimized):", self.styles['Normal'])
                        elements.append(after_header)
                        
                        after_code = Paragraph(example["after"], self.styles['CodeStyle'])
                        elements.append(after_code)
                        
                        elements.append(Spacer(1, 12))
        
        return elements
    
    def generate_csv_report(
        self, 
        analysis_results: Dict[str, Any], 
        output_path: str = "carbon_analysis_report.csv"
    ) -> str:
        """
        Generate a CSV report with key metrics.
        
        Args:
            analysis_results (Dict): Analysis results
            output_path (str): Output file path
            
        Returns:
            str: Path to generated CSV file
        """
        try:
            with open(output_path, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                
                # Write header
                writer.writerow([
                    "Metric", "Value", "Category", "Description"
                ])
                
                # Write optimization score
                if "optimization_score" in analysis_results:
                    writer.writerow([
                        "Optimization Score",
                        analysis_results["optimization_score"],
                        "Overall",
                        "Code optimization score out of 100"
                    ])
                
                # Write emissions multiplier
                if "estimated_emissions_multiplier" in analysis_results:
                    writer.writerow([
                        "Emissions Multiplier",
                        analysis_results["estimated_emissions_multiplier"],
                        "Emissions",
                        "Estimated emissions multiplier compared to baseline"
                    ])
                
                # Write code metrics
                if "code_metrics" in analysis_results:
                    metrics = analysis_results["code_metrics"]
                    for key, value in metrics.items():
                        if isinstance(value, (int, float)):
                            writer.writerow([
                                key.replace('_', ' ').title(),
                                value,
                                "Code Structure",
                                f"Code {key.replace('_', ' ')} metric"
                            ])
                
                # Write pattern analysis
                if "pattern_analysis" in analysis_results:
                    patterns = analysis_results["pattern_analysis"]
                    for pattern, detected in patterns.items():
                        if isinstance(detected, bool):
                            writer.writerow([
                                f"{pattern.replace('_', ' ').title()} Detected",
                                "Yes" if detected else "No",
                                "Pattern Detection",
                                f"Whether {pattern} pattern was detected"
                            ])
                
                # Write performance metrics
                if "profiling_results" in analysis_results:
                    profiling = analysis_results["profiling_results"]
                    if "profiling" in profiling:
                        perf_metrics = profiling["profiling"]
                        for key, value in perf_metrics.items():
                            if isinstance(value, (int, float)):
                                writer.writerow([
                                    key.replace('_', ' ').title(),
                                    value,
                                    "Performance",
                                    f"Performance metric: {key}"
                                ])
            
            return output_path
            
        except Exception as e:
            raise Exception(f"Failed to generate CSV report: {str(e)}")
    
    def generate_json_report(
        self, 
        analysis_results: Dict[str, Any], 
        output_path: str = "carbon_analysis_report.json"
    ) -> str:
        """
        Generate a JSON report with all analysis data.
        
        Args:
            analysis_results (Dict): Analysis results
            output_path (str): Output file path
            
        Returns:
            str: Path to generated JSON file
        """
        try:
            # Add metadata
            report_data = {
                "metadata": {
                    "generated_at": datetime.now().isoformat(),
                    "tool_version": "Carbon Emission Analyzer v1.0",
                    "report_type": "Full Analysis Report"
                },
                "analysis_results": analysis_results
            }
            
            with open(output_path, 'w', encoding='utf-8') as jsonfile:
                json.dump(report_data, jsonfile, indent=2, ensure_ascii=False)
            
            return output_path
            
        except Exception as e:
            raise Exception(f"Failed to generate JSON report: {str(e)}")
