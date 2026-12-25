"""
Agni Tracing Module

This module provides OpenTelemetry-based tracing capabilities for Agni agents.
It uses the openinference-instrumentation-agni package for automatic instrumentation
and provides a custom DatabaseSpanExporter to store traces in the Agni database.
"""

from agni.tracing.exporter import DatabaseSpanExporter
from agni.tracing.setup import setup_tracing

__all__ = ["DatabaseSpanExporter", "setup_tracing"]
