from loom.environment.pocketbase import DatabaseProvisioner
p = DatabaseProvisioner(pb_url='http://loom-zulu-pocketbase:8090')
print(p.ensure_admin())