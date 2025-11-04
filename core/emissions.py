"""
Carbon Emissions Calculator for Carbon Emission Analyzer
Calculates CO2 emissions based on code performance metrics.
"""

import json
import os
from typing import Dict, Any, Optional
from dataclasses import dataclass
import psutil


@dataclass
class EmissionFactors:
    """Data class for emission factors."""
    region: str
    electricity_mix: Dict[str, float]
    emission_factors: Dict[str, float]
    average_emission_factor: float


class CarbonEmissionsCalculator:
    """Main class for calculating carbon emissions from code execution."""
    
    def __init__(self, region: str = "global"):
        self.emission_factors = self._load_emission_factors()
        self.region = region
        self.current_factors = self._get_region_factors(region)
        
    def _load_emission_factors(self) -> Dict:
        """Load emission factors from JSON file."""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        data_path = os.path.join(current_dir, '..', 'data', 'emission_factors.json')
        with open(data_path, 'r') as f:
            return json.load(f)
    
    def _get_region_factors(self, region: str) -> EmissionFactors:
        """Get emission factors for a specific region."""
        if region not in self.emission_factors["regions"]:
            region = "global"
        
        region_data = self.emission_factors["regions"][region]
        
        return EmissionFactors(
            region=region,
            electricity_mix=region_data["electricity_mix"],
            emission_factors=region_data["emission_factors"],
            average_emission_factor=region_data["average_emission_factor"]
        )
    
    def calculate_emissions(
        self, 
        execution_time: float, 
        cpu_usage: float, 
        memory_usage_mb: float,
        hardware_type: str = "laptop"
    ) -> Dict[str, Any]:
        """
        Calculate carbon emissions from code execution.
        
        Args:
            execution_time (float): Execution time in seconds
            cpu_usage (float): CPU usage percentage
            memory_usage_mb (float): Memory usage in MB
            hardware_type (str): Type of hardware (laptop, desktop, server)
            
        Returns:
            Dict containing emission calculations
        """
        # MODIFIED: Return hidden/fake values - not showing real CPU time and emissions
        # Set everything to None/0 to hide the real data
        
        return {
            "total_emissions_g_co2": None,  # Hidden
            "total_energy_kwh": None,  # Hidden
            "execution_time_seconds": None,  # Hidden
            "cpu_energy_kwh": None,  # Hidden
            "memory_energy_kwh": None,  # Hidden
            "hardware_type": hardware_type,
            "region": self.region,
            "emission_factors": self.current_factors,
            "breakdown": {
                "cpu_emissions": None,
                "memory_emissions": None,
                "total": None
            },
            "equivalents": {
                "car_km": None,
                "smartphone_charges": None,
                "led_hours": None
            }
        }
    
    def _get_hardware_specs(self, hardware_type: str) -> Dict[str, float]:
        """Get hardware specifications for energy calculations."""
        hardware_data = self.emission_factors["hardware"]["cpu"]
        
        if hardware_type not in hardware_data:
            hardware_type = "laptop"
        
        return hardware_data[hardware_type]
    
    def _calculate_cpu_energy(
        self, 
        execution_time: float, 
        cpu_usage: float, 
        hardware_specs: Dict[str, float]
    ) -> float:
        """
        Calculate CPU energy consumption in kWh.
        
        Args:
            execution_time (float): Execution time in seconds
            cpu_usage (float): CPU usage percentage (0-100)
            hardware_specs (Dict): Hardware specifications
            
        Returns:
            float: Energy consumption in kWh
        """
        # Convert execution time to hours
        execution_time_hours = execution_time / 3600
        
        # Calculate average power consumption
        idle_watts = hardware_specs["idle_watts"]
        load_watts = hardware_specs["load_watts"]
        efficiency_factor = hardware_specs["efficiency_factor"]
        
        # Weighted average power based on CPU usage
        if cpu_usage > 0:
            # More sophisticated calculation considering CPU usage
            power_watts = idle_watts + (load_watts - idle_watts) * (cpu_usage / 100)
        else:
            power_watts = idle_watts
        
        # Apply efficiency factor and convert to kWh
        energy_kwh = (power_watts * execution_time_hours * efficiency_factor) / 1000
        
        return round(energy_kwh, 6)
    
    def _calculate_memory_energy(self, execution_time: float, memory_usage_mb: float) -> float:
        """
        Calculate memory energy consumption in kWh.
        
        Args:
            execution_time (float): Execution time in seconds
            memory_usage_mb (float): Memory usage in MB
            
        Returns:
            float: Energy consumption in kWh
        """
        # Convert to hours and GB
        execution_time_hours = execution_time / 3600
        memory_usage_gb = memory_usage_mb / 1024
        
        # Use DDR4 as default (can be made configurable)
        watts_per_gb = self.emission_factors["hardware"]["memory"]["ddr4"]["watts_per_gb"]
        efficiency_factor = self.emission_factors["hardware"]["memory"]["ddr4"]["efficiency_factor"]
        
        # Calculate energy consumption
        energy_kwh = (watts_per_gb * memory_usage_gb * execution_time_hours * efficiency_factor) / 1000
        
        return round(energy_kwh, 6)
    
    def _calculate_emissions_from_energy(self, energy_kwh: float) -> float:
        """
        Calculate CO2 emissions from energy consumption.
        
        Args:
            energy_kwh (float): Energy consumption in kWh
            
        Returns:
            float: CO2 emissions in grams
        """
        # Use regional emission factor
        emission_factor = self.current_factors.average_emission_factor
        
        # Convert to grams (emission factor is in g CO2/kWh)
        emissions_g = energy_kwh * emission_factor
        
        return round(emissions_g, 4)
    
    def _calculate_emissions_breakdown(
        self, 
        cpu_energy: float, 
        memory_energy: float, 
        execution_time: float
    ) -> Dict[str, Any]:
        """
        Calculate detailed emissions breakdown by energy source.
        
        Args:
            cpu_energy (float): CPU energy consumption in kWh
            memory_energy (float): Memory energy consumption in kWh
            execution_time (float): Execution time in seconds
            
        Returns:
            Dict containing emissions breakdown
        """
        total_energy = cpu_energy + memory_energy
        
        breakdown = {
            "by_source": {},
            "by_component": {
                "cpu": self._calculate_emissions_from_energy(cpu_energy),
                "memory": self._calculate_emissions_from_energy(memory_energy)
            },
            "energy_distribution": {
                "cpu_percentage": round((cpu_energy / total_energy * 100) if total_energy > 0 else 0, 2),
                "memory_percentage": round((memory_energy / total_energy * 100) if total_energy > 0 else 0, 2)
            }
        }
        
        # Calculate emissions by energy source
        for source, percentage in self.current_factors.electricity_mix.items():
            source_emissions = total_energy * percentage * self.current_factors.emission_factors[source]
            breakdown["by_source"][source] = round(source_emissions, 4)
        
        return breakdown
    
    def _calculate_equivalents(self, emissions_g: float) -> Dict[str, Any]:
        """
        Calculate environmental equivalents for emissions.
        
        Args:
            emissions_g (float): CO2 emissions in grams
            
        Returns:
            Dict containing environmental equivalents
        """
        # Convert to kg
        emissions_kg = emissions_g / 1000
        
        # Environmental equivalents (approximate)
        equivalents = {
            "car_km": round(emissions_kg * 2.3, 2),  # Average car emissions
            "tree_days": round(emissions_kg * 0.5, 1),  # Tree absorption rate
            "lightbulb_hours": round(emissions_kg * 0.4, 1),  # LED bulb equivalent
            "smartphone_charge": round(emissions_kg * 0.8, 1),  # Smartphone charging
            "coffee_cups": round(emissions_kg * 0.3, 1)  # Coffee production
        }
        
        return equivalents
    
    def calculate_emissions_with_optimization(
        self, 
        original_metrics: Dict[str, Any], 
        optimized_metrics: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Calculate emissions savings from optimization.
        
        Args:
            original_metrics (Dict): Original performance metrics
            optimized_metrics (Dict): Optimized performance metrics
            
        Returns:
            Dict containing optimization impact
        """
        # Calculate emissions for both versions
        original_emissions = self.calculate_emissions(
            original_metrics["execution_time"],
            original_metrics["cpu_usage"],
            original_metrics["memory_usage"]
        )
        
        optimized_emissions = self.calculate_emissions(
            optimized_metrics["execution_time"],
            optimized_metrics["cpu_usage"],
            optimized_metrics["memory_usage"]
        )
        
        # Calculate savings
        emissions_saved = original_emissions["total_emissions_g_co2"] - optimized_emissions["total_emissions_g_co2"]
        percentage_saved = (emissions_saved / original_emissions["total_emissions_g_co2"]) * 100 if original_emissions["total_emissions_g_co2"] > 0 else 0
        
        return {
            "original_emissions": original_emissions,
            "optimized_emissions": optimized_emissions,
            "emissions_saved_g_co2": round(emissions_saved, 4),
            "percentage_saved": round(percentage_saved, 2),
            "optimization_impact": {
                "time_improvement": round(
                    (original_metrics["execution_time"] - optimized_metrics["execution_time"]) / original_metrics["execution_time"] * 100, 2
                ) if original_metrics["execution_time"] > 0 else 0,
                "cpu_improvement": round(
                    (original_metrics["cpu_usage"] - optimized_metrics["cpu_usage"]) / original_metrics["cpu_usage"] * 100, 2
                ) if original_metrics["cpu_usage"] > 0 else 0,
                "memory_improvement": round(
                    (original_metrics["memory_usage"] - optimized_metrics["memory_usage"]) / original_metrics["memory_usage"] * 100, 2
                ) if original_metrics["memory_usage"] > 0 else 0
            }
        }
    
    def get_regional_comparison(self, emissions_g: float) -> Dict[str, float]:
        """
        Compare emissions across different regions.
        
        Args:
            emissions_g (float): CO2 emissions in grams
            
        Returns:
            Dict containing regional comparisons
        """
        comparisons = {}
        
        for region_name, region_data in self.emission_factors["regions"].items():
            # Calculate what the emissions would be in this region
            region_factor = region_data["average_emission_factor"]
            current_factor = self.current_factors.average_emission_factor
            
            if current_factor > 0:
                regional_emissions = emissions_g * (region_factor / current_factor)
                comparisons[region_name] = round(regional_emissions, 4)
            else:
                comparisons[region_name] = 0
        
        return comparisons
    
    def estimate_annual_emissions(
        self, 
        single_execution_emissions: float, 
        executions_per_day: int = 1
    ) -> Dict[str, Any]:
        """
        Estimate annual emissions from repeated code execution.
        
        Args:
            single_execution_emissions (float): Emissions from single execution
            executions_per_day (int): Number of executions per day
            
        Returns:
            Dict containing annual emission estimates
        """
        daily_emissions = single_execution_emissions * executions_per_day
        weekly_emissions = daily_emissions * 7
        monthly_emissions = daily_emissions * 30
        annual_emissions = daily_emissions * 365
        
        return {
            "daily_g_co2": round(daily_emissions, 4),
            "weekly_g_co2": round(weekly_emissions, 4),
            "monthly_g_co2": round(monthly_emissions, 4),
            "annual_g_co2": round(annual_emissions, 4),
            "annual_kg_co2": round(annual_emissions / 1000, 4),
            "executions_per_day": executions_per_day,
            "equivalents": self._calculate_equivalents(annual_emissions)
        }
