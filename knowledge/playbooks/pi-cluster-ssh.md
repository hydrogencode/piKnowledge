title: Control several Pis at once
keywords: birden çok pi, multiple pis, cluster, küme, parallel ssh, ansible
1. Set SSH keys for each Pi and give them hostnames.
2. Run the same command on all with a small loop over hostnames, or use parallel-ssh or Ansible.
3. Keep an inventory file with names and roles.
Pitfalls: running destructive commands everywhere at once.
