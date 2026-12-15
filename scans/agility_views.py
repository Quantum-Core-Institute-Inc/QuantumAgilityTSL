"""Django views for the crypto-agility dashboard.

Evidence-first. Renders the template with prepared observational data.
"""
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_safe
from django.shortcuts import render
from agility_dashboard import prepare_agility_view

@staff_member_required
@require_safe
def agility_dashboard(request):
    """Simple staff-only view. In a full deployment this would load real reports and drills."""
    # Placeholder empty payload; replace with real data sources
    payload = prepare_agility_view({})
    return render(request, "agility_dashboard.html", {"agility": payload})
