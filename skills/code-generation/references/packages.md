# Packages

What a package holds, how its index draws it, which folder a file goes in, how a folder tree grows, and where construction across packages lives.

## One whole, or one kind

A package is one of two shapes, never a mix. Opening the folder then shows at once whether its files are parts of something or peers.

| Shape      | Holds                                                         | Entry point | Named after                             |
|------------|---------------------------------------------------------------|-------------|-----------------------------------------|
| Whole      | One complex concept broken into files: an entry and its parts | One         | The entry, or the concept it stands for |
| Collection | Peers of one kind, such as models or utilities                | None        | The kind, or what the peers work on     |

- Test a whole by its parts: each file is there because the entry needs it, or because the entry returns it. A file that fails is another concept, and goes in a package of its own.
- A part that is itself complex becomes a whole in a subfolder, so the folder tree shows the hierarchy.
- A collection's files do not build on each other. Once one is the entry to the others, it is a whole: move it and its parts out.
- Where outsiders use several unrelated services from one folder, it holds several wholes. Give each its own folder rather than adding a facade whose only behaviour is delegation.
- Expose a whole's entry, the values it takes and returns, and any part the wiring package constructs. Hide the rest by whatever means the language has.

## The diagram in the index

The file that declares what a package exposes, such as index.ts or package-info.java, opens with a comment holding an ASCII diagram of the package's key classes:

```text
OrderCanceller --> CancellationChecker
      |
      +----------> OrderRepository --> [Orders database]
      |
      +----------> RefundSender -----> [Payments API]
```

- An arrow means uses, from client to supplier. Square brackets mark an external.
- Draw the entry and the classes that do the work. Leave out models, helpers and tests.
- Show a class of another package only where a key class uses it, as Package.Class.
- A change to the key classes or how they relate updates the diagram. An index the change does not touch gains none.
- A package with no such file, as a collection may have, needs no diagram.

## The three stages

Package structure follows the number of subdomains, not the number of files. Read which stage the codebase is in before adding a folder.

| Stage | Shape                                       | Group by                       |
|-------|---------------------------------------------|--------------------------------|
| 1     | One subdomain, small enough to read at once | Building block                 |
| 2     | Several subdomains                          | Subdomain, no kind folders     |
| 3     | A subdomain over the package file limit     | Subdomain, then building block |

- Building block folders, or kind folders, are models, services and repositories. At stage 3 the subdomain's entry stays at its root, above them.
- Reaching for them at stage 2 is the common mistake. It separates each value object from its only reader, the pairing the subdomain folder exists to preserve.
- A folder holding one file costs more than it saves, so a subdomain with a single value object keeps it in the root at any stage.

Two tests before taking stage 3, in order:

1. Is the folder one subdomain, or two wearing one name? Check what imports each file: a cluster nothing outside it imports is a subdomain waiting to be named. Splitting by concept beats splitting by kind, because each half then explains itself.
2. Would each kind folder stay well under the limit? A models folder that lands one file below the cap has bought a directory hop and nothing else.

## Where a file goes

- Keep at a package's root only its entry and what spans its sub-packages.
- A value read by one package sits beside its reader. One read by several belongs to none of them, but move it out only where it sits in a cycle, or where its package hides it from them.
- A repository never lives in a models folder; it sits beside the services that use it. The test is a mutable collection surviving across calls, not the presence of methods: a value object may answer questions about itself.
- Write down in the repo's own docs which folders exist, what each owns, and the placement test for any boundary two of them could claim.

## Where construction lives

Construction that crosses a package boundary belongs in one wiring package, the composition root. It holds no behaviour, and it is the only place allowed to construct another package's classes. It reaches them through what that package exposes, like any other outsider.

- Let the nesting of its scopes show their lifetimes, rather than leaving it to a comment.
- Live values arrive as a read, not a copy. A scope holding a settings snapshot freezes them; holding a function that reads them does not.
- Write it by hand, with no dependency injection library, so the compiler checks it.
