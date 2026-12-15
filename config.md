# Anki French Keyboard — Configuration

## Keyboard visibility

- `teclado_oculto`: Controls the visibility of the virtual keyboard.
- `true`: Hidden.
- `false`: Visible.

This preference is automatically saved when the
keyboard is shown or hidden.

## Keyboard shortcuts

The `atajos` object defines the keyboard shortcuts.

Press Alt + Key to insert a lowercase character.
Press Alt + Shift + Key to insert an uppercase character.

### Key identifiers

- `KeyA` to `KeyZ`: Letter keys.
- `Digit0` to `Digit9`: Number keys.

### Example

To assign the cedilla to Alt + B instead of Alt + C,
replace:

```json
"KeyC": "ç"
```

with:

```json
"KeyB": "ç"
```

## Important

- Keep all keys and characters inside double quotes.
- Separate entries with commas.
- Do not add a comma after the last entry.
- Avoid conflicts with existing Anki shortcuts.
- Use a single supported French character per shortcut.

## Restore defaults

Use the Restore Defaults button in the configuration
window to recover the original settings.

## Version 1.1.0

- Alt + L: l’
- Alt + Shift + L: L’

Existing configurations are automatically migrated.
Custom keyboard shortcuts are preserved.
If Alt + L is already assigned, the existing assignment is retained.