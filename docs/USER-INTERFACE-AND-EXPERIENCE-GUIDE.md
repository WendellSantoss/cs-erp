# CS-ERP User Interface and Experience Guide

This document records the visual guidelines applied to the CS-ERP web interface. The goal is to maintain a consistent experience across modules without turning animations and effects into obstacles to daily work.

## Principles

- **Operational clarity:** titles, primary actions, and states must be easy to locate.
- **Consistency:** buttons, fields, cards, tables, and indicators must follow shared patterns.
- **Feedback:** interactions must display visual focus, selection, hover, loading, and unavailable states.
- **Responsiveness:** dashboards must remain usable on smaller screens, with scrollable tables and adaptive navigation.
- **Accessibility:** visible keyboard focus, adequate contrast, and respect for the operating system's reduced-motion preference.
- **Restraint:** short transitions help guide users; continuous animations and excessive effects should be avoided.

## Visual identity

The interface uses a neutral foundation for extended reading, blue for actions and selected states, light surfaces for content, and dark navigation to separate the workspace. Soft borders, subtle shadows, and consistent corner radii establish hierarchy without competing with the data.

## Components and patterns

### Navigation
- The sidebar clearly distinguishes the active item.
- The mobile menu must open and close without permanently hiding content.
- The header remains visible while scrolling to preserve screen context.

### Cards and indicators
- Indicators summarize information; they do not replace detailed reports.
- Cards may use subtle elevation on hover.
- Important content must remain readable without relying on color or animation.

### Forms
- Labels must remain visible.
- Focused fields receive a highlight and perceptible outline.
- Confirmation and cancellation actions must be visually distinct.
- Error messages must explain what needs to be corrected.

### Tables
- Headers must have a clear visual hierarchy.
- Rows may be subtly highlighted during pointer navigation.
- On narrow screens, tables must support horizontal scrolling without breaking the layout.

### Animations
- Entrance transitions must be brief and must not block interaction.
- Hover and pressed states must provide immediate visual feedback.
- No data or action may depend exclusively on motion.
- The `prefers-reduced-motion` setting must be respected.

## Review before publishing a screen

1. Check the hierarchy of title, description, and primary action.
2. Review empty, loading, error, and success states.
3. Test keyboard navigation and visible focus.
4. Check mobile width and table scrolling.
5. Verify text contrast and readability.
6. Confirm animations do not interfere with users who reduce motion.
7. Validate the actual behavior of buttons and forms; appearance does not replace functional integration.

## Scope of this layer

The complementary rules in this guide are located in `frontend/src/styles/global.css`. They refine existing components and do not, by themselves, represent implementation of new business modules.
