from django.shortcuts import render, redirect
from .models import DHCPLease
from . import utils # Import our logic file (utils.py)
import datetime

def index_view(request):
    """
    Main page view. Handles both GET (showing form) and POST (processing form).
    """
    if request.method == 'POST':
        # 1. Get data from form
        mac = request.POST.get('mac_address')
        version = request.POST.get('dhcp_version')

        assigned_ip = None

        # 2. Call the correct logic utility
        if version == 'DHCPv6':
            # Use the global IPv6 logic
            try:
                assigned_ip = utils.create_ipv6_global(mac)
            except ValueError as e:
                # Handle bad MAC address format
                context = {'error': str(e)}
                return render(request, 'index.html', context)
        else:
            # Use the DHCPv4 placeholder logic
            assigned_ip = utils.assign_dhcpv4(mac)

        if assigned_ip:
            # 3. Save to database (or update if it already exists)
            # .update_or_create() is perfect for this
            lease, created = DHCPLease.objects.update_or_create(
                mac_address=mac,
                defaults={
                    'assigned_ip': assigned_ip,
                    'dhcp_version': version,
                    'lease_time': 3600, # Default
                    'created_at': datetime.datetime.now()
                }
            )

        # 4. Redirect to the results page (Lease Viewer)
        return redirect('lease_viewer')

    # If it's a GET request, just show the form
    return render(request, 'index.html')

def lease_viewer_view(request):
    """
    Fetches all leases from the database and displays them.
    """
    # Fetch all objects, ordered by newest first
    all_leases = DHCPLease.objects.all().order_by('-created_at')
    context = {
        'leases': all_leases
    }
    return render(request, 'leases.html', context)
