# Java Unit Tests

JUnit, Mockito and AssertJ mechanics for the rules in SKILL.md. Read for any *Test.java, *Test.kt, *IT.java or *ComponentTest.java.

## Naming and grouping

- Name tests [action][Outcome]When[Context]: returnsEmptyMapWhenCacheDisabled. No test or should prefix.
- Group tests with @Nested classes, by shared setup or by method under test.

## Builders

The rules are in SKILL.md. The example shows them in Kotlin.

```kotlin
// BAD: the one relevant field is lost in the boilerplate, and the next case copies all of it
val item =
    LineItem(
        type = ItemType.Physical,
        couponCode = null,
        productName = "testProduct",
        sku = "10001"
    )

// GOOD, for a test that asserts on sku: the builder holds the fields that assertion ignores
private fun physicalItem(sku: String? = null) =
    LineItem(
        type = ItemType.Physical,
        couponCode = null,
        productName = "testProduct",
        sku = sku
    )

val item = physicalItem(sku = "10001")
```

Name the parameter at the call site when the value alone does not say which field it is. `physicalItem("10001")` reads as an unlabelled string; `physicalItem(sku = "10001")` reads as the case.

## setUp placement

Only use `@BeforeEach setUp()` when a nested class has multiple tests sharing setup. Single-test nested
classes: inline the setup into the test method. Top-level `@BeforeEach` should only contain setup shared
by all nested classes.

```java
// BAD: setUp for a single test
@Nested
class WhenCacheIsDisabled {
    @BeforeEach
    void setUp() {
        settings.setCacheEnabled(false);
    }
    @Test
    void returnsEmptyMap() {
        var result = examinee.doSomething();
        assertThat(result).isEmpty();
    }
}

// GOOD: inlined
@Nested
class WhenCacheIsDisabled {
    @Test
    void returnsEmptyMap() {
        settings.setCacheEnabled(false);
        var result = examinee.doSomething();
        assertThat(result).isEmpty();
    }
}
```

## Mocking and verification

- Use `any()` only in a stub, never in a `verify`.
- Use `ArgumentCaptor` for an awkward argument.

## Assertions

Single element collections. Use `singleElement()` instead of `hasSize(1)` plus an index:

```java
// BAD
assertThat(result).hasSize(1);
assertThat(result.getFirst().isRequired()).isTrue();

// GOOD
assertThat(result).singleElement()
        .returns(true, Setting::isRequired);
```

Chain `.returns()` for multiple properties, or use `.isEqualTo()` for whole-object comparison:

```java
assertThat(result).singleElement()
        .returns(true, Setting::isDefault)
        .returns(true, Setting::isRequired);

assertThat(resultA).singleElement().isEqualTo(settingA);
```

Maps. Use `containsOnlyKeys()` so unexpected keys fail the test:

```java
// BAD: passes even with extra keys present
assertThat(result).containsKey(key1);

// GOOD
assertThat(result).containsOnlyKeys(key1, key2);
```

Combine with `singleElement()` when map values are lists:

```java
assertThat(result).containsOnlyKeys(key1, key2);
assertThat(result.get(key1)).singleElement()
        .returns(true, Setting::isDefault);
```

Empty collections. Use `isEmpty()`, not `hasSize(0)`.
