# HomeKit Entity Exclusion Feature

## Overview
The HomeKit integration supports excluding specific entities from being exposed to HomeKit. This feature allows you to include an entire domain while excluding specific entities that you don't want to appear in HomeKit.

## Configuration via UI

### Step 1: Configure HomeKit Integration
1. Go to **Settings** → **Devices & Services** → **HomeKit**
2. Click **Configure** on your HomeKit bridge

### Step 2: Select Inclusion Mode
1. In the configuration dialog, select **Inclusion mode**: `exclude`
2. Select the domains you want to include

### Step 3: Select Entities to Exclude
1. You'll be presented with all entities from the selected domains
2. Select the specific entities you want to **exclude** from HomeKit
3. All other entities from those domains will be included

## Example Use Cases

### Example 1: Include All Lights Except Specific Ones
**Scenario**: You want all your lights in HomeKit except for some utility lights

**Configuration**:
- Domains: `light`
- Inclusion mode: `exclude`
- Excluded entities: `light.utility_room`, `light.garage_workbench`

**Result**: All lights will appear in HomeKit except the two excluded ones

### Example 2: Include All Climate Devices Except One
**Scenario**: You have multiple thermostats but one is managed by another system

**Configuration**:
- Domains: `climate`
- Inclusion mode: `exclude`  
- Excluded entities: `climate.pool_heater`

**Result**: All climate devices appear in HomeKit except the pool heater

## Technical Details

### Filter Structure
When using exclude mode, the HomeKit integration creates a filter with:
```python
{
    "include_domains": ["light", "switch"],
    "exclude_entities": ["light.excluded_1", "switch.excluded_2"],
    "include_entities": [],
    "exclude_domains": []
}
```

### How Filtering Works
1. The integration first includes all entities from `include_domains`
2. Then explicitly removes entities listed in `exclude_entities`
3. Entities with categories (diagnostic, config) are automatically excluded unless explicitly included
4. Hidden entities are automatically excluded unless explicitly included

## Comparison: Include vs Exclude Mode

### Include Mode
- **When to use**: You want to expose only specific entities
- **Behavior**: Only selected entities from chosen domains are exposed
- **Example**: Select domains "light, switch", then pick 5 specific entities

### Exclude Mode  
- **When to use**: You want to expose most entities in a domain except a few
- **Behavior**: All entities from chosen domains are exposed except the excluded ones
- **Example**: Select domains "light, switch", then exclude 2 specific entities

## YAML Configuration (Advanced)

For YAML-based configuration, you can specify the filter directly:

```yaml
homekit:
  - name: Home Assistant Bridge
    port: 21063
    filter:
      include_domains:
        - light
        - switch
        - climate
      exclude_entities:
        - light.utility_room
        - light.garage_workbench  
        - switch.test_switch
```

## Testing

The exclude entities feature is thoroughly tested in:
- `tests/components/homekit/test_config_flow.py` - UI configuration flow tests
- `tests/components/homekit/test_homekit.py` - Runtime filtering tests

Example test:
```python
async def test_homekit_entity_exclude_entities(hass: HomeAssistant) -> None:
    """Test excluding specific entities from HomeKit."""
    # Include all lights but exclude specific ones
    entity_filter = generate_filter(
        ["light"],  # include_domains
        [],  # include_entities
        [],  # exclude_domains
        ["light.excluded_1", "light.excluded_2"]  # exclude_entities
    )
    # ... test verification
```

## Troubleshooting

### Entity Still Appears in HomeKit
1. Verify the entity is actually in the exclude list
2. Restart the HomeKit bridge after configuration changes
3. Check that the entity's domain is in the include_domains list

### All Entities Excluded
1. Ensure you selected domains in include_domains
2. Verify you're using exclude mode, not include mode
3. Check the entity is not hidden or categorized

### Cannot Find Exclude Option
1. Make sure you're editing an existing HomeKit bridge (not creating a new one)
2. Check you're in bridge mode (not accessory mode)
3. Ensure you selected "exclude" in the inclusion mode dropdown
