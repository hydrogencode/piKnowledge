title: Verify Ansible playbook idempotency in custom tasks
keywords: ansible playbook idempotency check, tekrarli calistirma ayni sonuc, ozel gorev test
1. Write custom tasks aiming for the same end state regardless of starting state.
2. Run the playbook twice in a row against the same target.
3. Confirm the second run reports no unexpected changes if nothing else changed.
4. Fix any task that behaves differently on repeated runs against an already-configured target.
Pitfalls: a custom task that isn't actually idempotent can cause unexpected changes or errors on a second run, undermining a core assumption many playbooks and related tooling rely on.
