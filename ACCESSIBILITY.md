# CS-ERP Accessibility Policy and Guide

## 1. Commitment

CS-ERP aims to provide an application that can be understood and used by people with different abilities, devices, assistive technologies, and interaction methods.

Accessibility must be part of planning, design, implementation, testing, and maintenance. It must not be treated only as a visual stage or an automated check before release.

This document defines goals and working criteria. Its existence does not mean that every page has been audited or that the system is fully compliant with WCAG, eMAG, or any certification.

## 2. Objectives

The interface should aim to:
- support navigation without relying exclusively on a mouse;
- provide an understandable semantic structure;
- give controls clear names and instructions;
- maintain visible and predictable focus;
- communicate errors and results perceptibly;
- avoid using color, sound, or motion as the only means of conveying information;
- allow zooming and reading without unnecessary content loss;
- respect interaction and reduced-motion preferences;
- work consistently across screen sizes;
- reduce cognitive effort in frequent administrative tasks.

## 3. References and scope

Use the following as design and evaluation references:
- Web Content Accessibility Guidelines (WCAG), in the applicable version;
- W3C accessibility documentation;
- HTML semantic standards;
- accessibility guidance from platforms and browsers;
- legal requirements applicable to the deployment context.

Criterion selection must consider the technology, audience, and actual usage context. Do not claim compliance with a standard without an appropriate assessment.

## 4. Semantic structure

- Use HTML elements according to their purpose.
- Organize headings in a logical hierarchy.
- Identify the main regions of each page.
- Prefer buttons for actions and links for navigation.
- Programmatically associate fields with labels.
- Group related controls using semantic structures.
- Avoid invalid nesting of interactive elements.
- Provide accessible names when visible text is insufficient.
- Use ARIA attributes only when necessary and consistently with native semantics.

The structure must allow assistive technologies to identify the organization and purpose of elements.

## 5. Keyboard and focus

Every essential feature must be operable by keyboard without requiring precise pointer movement.

Review criteria:
- tab order follows the logical content sequence;
- all interactive controls receive focus when needed;
- the focus indicator is clearly visible;
- no keyboard traps exist;
- menus, dialogs, and composite components behave predictably;
- focus is moved appropriately when a dialog opens;
- focus returns to the appropriate context when a dialog closes;
- shortcuts do not conflict with browser or assistive technology features;
- important actions do not depend exclusively on drag and drop.

Do not remove focus outlines without providing an equivalent visual alternative.

## 6. Forms and validation

Forms are central to an ERP and must be especially clear.

- Every field must have an identifiable label.
- Instructions must appear before or alongside the relevant field.
- Required fields must be indicated through text or an accessible mechanism, not color alone.
- Expected formats must be explained.
- Errors must identify the field and explain how to correct it.
- Validation messages must be programmatically associated with the control.
- Preserve valid values when an error occurs whenever it is safe.
- Fields containing sensitive data must explain their purpose and handling.
- Confirmations should be used for irreversible or high-impact actions.

Avoid showing only a generic message at the top when the specific field requiring correction can be identified.

## 7. Text, reading, and comprehension

- Use direct language and concise sentences.
- Explain acronyms and specialized terms when necessary.
- Avoid instructions that depend only on position, color, or appearance.
- Maintain sufficient contrast between text and background.
- Avoid turning long paragraphs into visually difficult blocks.
- Use descriptive headings and lists to organize procedures.
- Use consistent names for equivalent actions.
- Explain the consequences of important operations before confirmation.

Clarity is especially important for financial, inventory, master-data, and data-changing workflows.

## 8. Color, contrast, and visual information

- Do not use color alone to indicate success, error, warning, or status.
- Combine colors with text, labeled icons, or other cues.
- Check contrast for text, essential icons, borders, and focus states.
- Do not use images of text when real text is possible.
- Ensure charts have titles, legends, and appropriate text alternatives.
- Do not rely only on charts to communicate values or trends.
- Make control states perceptibly distinct.

Contrast assessment must consider normal text, enlarged text, and relevant graphical components according to the selected reference criterion.

## 9. Images, icons, and media

- Informative images must have alternative text that communicates their purpose.
- Decorative images should be ignored by assistive technologies.
- Action icons need accessible names.
- Do not use emojis or isolated symbols as the only label for an important action.
- Future video or audio content should consider captions, transcripts, or appropriate alternatives.
- Complex visual content, such as charts, should have a text explanation or accessible data.

Alternative text must not repeat unnecessary information or invent details that are not present in the image.

## 10. Tables, lists, and business data

Tables must have identifiable headers and clear relationships between rows and columns. Do not use tables solely for layout.

For large tables:
- keep titles and headers understandable;
- identify the purpose of row-level actions;
- do not rely exclusively on position to explain content;
- support navigation and reading on smaller screens;
- provide an alternative query method when a tabular structure is unsuitable.

Lists, filters, and results must clearly communicate quantity, state, and context. Pagination and filters need understandable labels.

## 11. Motion, time, and notifications

- Avoid animations that add no information.
- Respect reduced-motion preferences when applicable.
- Do not use flashing effects that may cause discomfort.
- Do not impose time limits without operational need.
- When a time limit is unavoidable, explain its existence and consequences.
- Important dynamic messages must be announced appropriately.
- Notifications must not continuously interrupt user tasks.

## 12. Responsiveness and zoom

Review the application at different screen widths and zoom levels. Essential content must not disappear merely because the screen is narrow.

Check:
- reading without unnecessary horizontal scrolling;
- controls with adequate size and spacing;
- fields and buttons that do not overlap;
- consistent mobile navigation;
- content that remains available when zoomed;
- dialogs that can be closed and operated on smaller screens;
- tables and dashboards with alternative presentations.

## 13. Reusable components

Shared components should provide accessible behavior by default. When creating or changing a component, document:
- purpose and usage context;
- expected accessible name;
- keyboard behavior;
- focus, disabled, loading, and error states;
- relationship between labels and content;
- ARIA usage, when needed;
- known limitations.

Fixing a shared component may benefit multiple screens; therefore, changes to it should include representative tests.

## 14. Testing and validation

Assessment must combine automated and manual checks.

### Automated checks
- structure and attribute analysis;
- detection of unlabeled fields;
- identification of common contrast issues;
- accessible-name inspection;
- detection of invalid interactive elements.

### Manual checks
- navigate from beginning to end using a keyboard;
- observe focus in menus, forms, and dialogs;
- test zoom and resizing;
- verify error and success messages;
- review alternative text;
- assess table and chart reading;
- use screen readers when available;
- validate complete workflows, not only isolated components.

Automated tools do not detect every issue and do not replace assessment with people and assistive technologies.

## 15. Pull request checklist

Before completing an interface change, consider:

- [ ] Appropriate semantic elements.
- [ ] Organized headings and regions.
- [ ] Fields with labels and instructions.
- [ ] Keyboard operation.
- [ ] Visible focus and logical order.
- [ ] Error messages associated with fields.
- [ ] Contrast and visual states reviewed.
- [ ] Information not conveyed by color alone.
- [ ] Images and icons have appropriate alternatives.
- [ ] Layout usable on smaller screens.
- [ ] Motion and notifications assessed.
- [ ] Automated and manual tests recorded.

Apply the checklist according to scope; non-applicable items may be justified in the pull request.

## 16. Reporting an accessibility barrier

When identifying an accessibility issue, open an issue without including personal data or confidential information. Provide:
1. the affected page or component;
2. the task you were trying to complete;
3. reproduction steps;
4. observed behavior;
5. expected behavior;
6. browser, device, and assistive technology, if relevant;
7. impact on task completion.

If the issue involves sensitive data or a vulnerability, use the appropriate private channel.

## 17. Prioritizing fixes

Prioritize barriers that:
- prevent access to essential functions;
- block authentication or form submission;
- prevent keyboard operation;
- hide critical messages;
- cause data loss or unintended actions;
- broadly affect shared components.

Priority should consider severity, number of people affected, task frequency, and availability of an accessible alternative.

## 18. Status and evolution

This guide defines development criteria; it is not a compliance report. The status of each screen must be verified through actual tests and reviews. Known issues should be recorded and tracked until resolved.

Contributions to this policy are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and follow the [Code of Conduct](CODE_OF_CONDUCT.md).

---

**Project:** [WendellSantoss/cs-erp](https://github.com/WendellSantoss/cs-erp)  
**Document:** Accessibility Policy and Guide  
**Language:** English
