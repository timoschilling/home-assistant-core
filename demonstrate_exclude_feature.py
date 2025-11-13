#!/usr/bin/env python3
"""
Demonstration of HomeKit Entity Exclusion Feature

This script demonstrates how the exclude_entities feature works in the
HomeKit integration. It shows the filtering logic in action.

NOTE: This is a simplified demonstration. The actual implementation
      is in homeassistant/helpers/entityfilter.py
"""


# Simplified demonstration of the filtering logic
def simple_entity_filter(entity_id, include_domains, exclude_entities):
    """
    Simplified version of the entity filter logic.
    
    Returns True if entity should be included, False otherwise.
    """
    # Get the domain from entity_id (e.g., "light" from "light.living_room")
    domain = entity_id.split('.')[0] if '.' in entity_id else ''
    
    # Check if entity is explicitly excluded
    if entity_id in exclude_entities:
        return False
    
    # Check if domain is included
    if domain in include_domains:
        return True
    
    return False


def demonstrate_exclude_entities():
    """Demonstrate the exclude_entities filtering."""
    
    print("=" * 70)
    print("HomeKit Entity Exclusion Feature Demonstration")
    print("=" * 70)
    print()
    
    # Example 1: Include all lights except specific ones
    print("Example 1: Include all lights domain, exclude specific entities")
    print("-" * 70)
    
    include_domains = ["light"]
    exclude_entities = ["light.utility_room", "light.garage"]
    
    test_entities = [
        "light.living_room",
        "light.bedroom",
        "light.utility_room",  # Should be excluded
        "light.garage",         # Should be excluded
        "light.kitchen",
        "switch.living_room",   # Wrong domain, should be excluded
    ]
    
    print(f"Filter configuration:")
    print(f"  Include domains: {include_domains}")
    print(f"  Exclude entities: {exclude_entities}")
    print()
    print("Filtering results:")
    
    for entity_id in test_entities:
        included = simple_entity_filter(entity_id, include_domains, exclude_entities)
        status = "✓ INCLUDED" if included else "✗ EXCLUDED"
        print(f"  {entity_id:30} -> {status}")
    
    print()
    print()
    
    # Example 2: Include multiple domains, exclude specific entities
    print("Example 2: Include multiple domains, exclude specific entities")
    print("-" * 70)
    
    include_domains_2 = ["light", "switch", "climate"]
    exclude_entities_2 = [
        "light.test_light",
        "switch.test_switch",
        "climate.old_thermostat",
    ]
    
    test_entities_2 = [
        "light.living_room",
        "light.test_light",          # Should be excluded
        "switch.bedroom",
        "switch.test_switch",        # Should be excluded
        "climate.main_floor",
        "climate.old_thermostat",    # Should be excluded
        "sensor.temperature",        # Wrong domain, should be excluded
    ]
    
    print(f"Filter configuration:")
    print(f"  Include domains: {include_domains_2}")
    print(f"  Exclude entities: {exclude_entities_2}")
    print()
    print("Filtering results:")
    
    for entity_id in test_entities_2:
        included = simple_entity_filter(entity_id, include_domains_2, exclude_entities_2)
        status = "✓ INCLUDED" if included else "✗ EXCLUDED"
        print(f"  {entity_id:30} -> {status}")
    
    print()
    print()
    
    # Example 3: Real-world scenario
    print("Example 3: Real-world scenario - Smart home with mixed devices")
    print("-" * 70)
    
    include_domains_3 = ["light", "switch", "climate", "fan"]
    exclude_entities_3 = [
        "light.utility_closet",      # Hidden utility light
        "switch.irrigation_valve",   # Managed by another system
        "climate.garage_heater",     # Not needed in HomeKit
        "fan.server_rack",           # Server cooling fan
    ]
    
    test_entities_3 = [
        "light.living_room",
        "light.bedroom",
        "light.utility_closet",      # Excluded
        "switch.living_room_lamp",
        "switch.irrigation_valve",   # Excluded
        "climate.main_floor",
        "climate.upstairs",
        "climate.garage_heater",     # Excluded
        "fan.bedroom_ceiling",
        "fan.server_rack",           # Excluded
        "sensor.temperature",        # Not in included domains
        "cover.garage_door",         # Not in included domains
    ]
    
    print(f"Filter configuration:")
    print(f"  Include domains: {include_domains_3}")
    print(f"  Exclude entities: {exclude_entities_3}")
    print()
    print("Filtering results:")
    
    for entity_id in test_entities_3:
        included = simple_entity_filter(entity_id, include_domains_3, exclude_entities_3)
        status = "✓ INCLUDED" if included else "✗ EXCLUDED"
        
        # Add explanation
        domain = entity_id.split('.')[0]
        if entity_id in exclude_entities_3:
            reason = "(explicitly excluded)"
        elif domain not in include_domains_3:
            reason = "(domain not included)"
        else:
            reason = ""
        
        print(f"  {entity_id:30} -> {status:15} {reason}")
    
    print()
    print("=" * 70)
    print("Summary:")
    print("=" * 70)
    print()
    print("The exclude_entities feature allows you to:")
    print("  • Include entire domains (e.g., all lights, all switches)")
    print("  • Exclude specific entities you don't want in HomeKit")
    print("  • Keep your HomeKit configuration clean and focused")
    print()
    print("This is especially useful when you have many entities but only")
    print("want to hide a few specific ones from HomeKit.")
    print()
    print("=" * 70)


if __name__ == "__main__":
    demonstrate_exclude_entities()

