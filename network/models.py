from django.db import models

class DHCPLease(models.Model):
    # Fields for the lease
    mac_address = models.CharField(max_length=17, unique=True)
    assigned_ip = models.CharField(max_length=45) # Long enough for IPv6
    dhcp_version = models.CharField(max_length=6) # DHCPv4 or DHCPv6
    lease_time = models.IntegerField(default=3600) # In seconds
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # This just makes it look nice in the admin panel
        return f"{self.mac_address} -> {self.assigned_ip} ({self.dhcp_version})"
