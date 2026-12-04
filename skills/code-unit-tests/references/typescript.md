# TypeScript Unit Tests

Vitest mechanics for the rules in SKILL.md. Read for any *.test.ts or *.spec.ts.

## Naming and grouping

- Name tests in the it() string as "does X when Y". Never start with "should".
- Nest describe blocks by execution context: the function or class, then "when context A", then further subdivision for complex scenarios.
- Use beforeEach for common data and spies at the level that needs them, and afterEach to clean up spies and other resources.

```typescript
describe('functionName', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  describe('when context A', () => {
    it('does X when condition Y', () => {
      // test
    })
  })
})
```

## Mocking

- Mock external dependencies at the module level with vi.mock().
- Use vi.mocked() for typed mock functions.
- Use a real class instance where a value object is expected: new ValidationResult([]) over { isValid: true, errors: [] }. The type checker then surfaces a missing method.

## Assertions

- toEqual for deep equality on objects and arrays.
- toBe for primitives and reference equality.
- toStrictEqual when distinguishing undefined properties matters.

## Builders

Place builders in the test utilities folder the repo's docs name. Use them in Arrange only; the expected value in an assertion is a plain object.

```typescript
describe('MyComponent', () => {
  let mockSettings: CreateOrOpenFilePluginSettings

  beforeEach(() => {
    mockSettings = aSettings()
      .withCommand(aCommand().withCommandName('Test Command 1').build())
      .build()
  })

  it('updates settings when command changes', async () => {
    await updateCommand(0, 'commandName', 'New Name')

    expect(mockUpdateSettings).toHaveBeenCalledWith({
      commandConfigs: [
        {
          commandName: 'New Name',
          templateFilePath: 'template.md',
          destinationFolderPattern: 'folder',
          fileNamePattern: 'file.md',
          timeShift: '',
          usePreviousNoteAsTemplate: false,
        },
      ],
    })
  })
})
```
