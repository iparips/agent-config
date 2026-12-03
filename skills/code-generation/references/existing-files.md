# Existing Files

The full rule set behind the Existing files section in SKILL.md, then the byte-for-byte test.

## Rules

- Preserve comment text, variable names, formatting, and structure on the existing path even when they look improvable.
- Branch additions on the existing path are fine. Branch inversions are not.
- Do not rename methods, classes, or fields as part of a behaviour change. Renames are their own PR.
- Do not reorder imports beyond what the IDE auto-orders.
- Genuine tidy-ups go in a separate follow-up ticket linked from the PR description. Do not bundle.
- After every edit to an existing file, re-read the changed lines and check them against these rules. Revert any line not required by the change.
- On precedence: these rules win on the existing path. The framework skills composed for the task win on the new path.

## Byte-for-byte extraction

```java
// BEFORE: original inline block
if (pendingItems.size() > 0) {
    orderRepository.saveAll(pendingItems);
}

// GOOD: extracted to a method, body unchanged
private Void saveItemsInline(OrderEvent event) {
    if (pendingItems.size() > 0) {
        orderRepository.saveAll(pendingItems);
    }
    return null;
}

// BAD: extracted AND "improved"
private Void saveItemsInline(OrderEvent event) {
    if (pendingItems.isEmpty()) {
        return null;
    }
    orderRepository.saveAll(pendingItems);
}
```

The BAD version inverts the condition, hoists an early return, and changes size() > 0 to isEmpty(). All three are tidy-ups masquerading as part of the extraction. Copy the original bytes into the new method, add the signature and the return, stop.
