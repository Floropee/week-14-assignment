def build_baggage_map(flight_manifest):
    return {item['tag_id']: item['passenger_name'] for item in flight_manifest}
def reconcile_bags(bag_map, scanned_tags):
    bag_map_set=set(bag_map)
    scanned_tags_set=set(scanned_tags)
    lost_bags=bag_map_set-scanned_tags_set
    mystery_bags=scanned_tags_set-bag_map_set
    return lost_bags,mystery_bags
def generate_lost_report(bag_map, lost_tag_set):
    sorted_tags= sorted(lost_tag_set,key=lambda tag: bag_map[tag])
    report= [f'MISSING: Bag {tag} (Owner: {bag_map[tag]})' for tag in sorted_tags]
    return report

manifest = [
    {'tag_id': "BAG-001", 'passenger_name': "Wei Chen"},
    {'tag_id': "BAG-002", 'passenger_name': "Anita Roy"},
    {'tag_id': "BAG-003", 'passenger_name': "Leo Das"}
]

scanned = ["BAG-001", "BAG-003", "BAG-999"]

bag_map=build_baggage_map(manifest)
lost_bags_set,mystery_bags_set=reconcile_bags(bag_map,scanned)
print(f'Lost Bags: {lost_bags_set}')
print(f'Mystery Bags: {mystery_bags_set}')
print(f'Report: {generate_lost_report(bag_map,lost_bags_set)}')