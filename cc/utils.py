"""Utility functions for Cloud Control"""
def print_instances_table(nodes):
    if not nodes:
        print("조회된 인스턴스가 없습니다.")
        return

    print(f"{'Provider':<8} {'Name':<25} {'State':<12} {'Public IP':<18} {'Zone':<15} {'Instance ID'}")
    print("-" * 90)

    for node in nodes:
        name = getattr(node, 'name', 'N/A')
        state = getattr(node, 'state', 'N/A')
        public_ip = getattr(node, 'public_ip', None) or 'N/A'
        zone = getattr(node, 'zone', 'N/A')
        instance_id = getattr(node, 'id', 'N/A')
        provider = getattr(node, 'cloud_disp', getattr(node, 'cloud', 'AWS'))

        print(f"{provider:<8} {name:<25} {state:<12} {public_ip:<18} {zone:<15} {instance_id}")