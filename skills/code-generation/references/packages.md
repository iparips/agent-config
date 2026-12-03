# Packages

Supporting detail for Size limits and package layout in SKILL.md: how a folder
tree grows, and which of the three stages a codebase is in.

## The three stages

Package structure follows the number of subdomains, not the number of files.
Read which stage you are in before adding a folder.

| Stage | Shape                      | Group by                       |
| ----- | -------------------------- | ------------------------------ |
| 1     | One domain or subdomain    | Building block                 |
| 2     | Several subdomains         | Subdomain                      |
| 3     | A subdomain over the limit | Subdomain, then building block |

### Stage 1: one subdomain

Group by kind at the root: models, services, repositories. The whole codebase
reads at once, so a kind folder costs nothing and says what each file is.

### Stage 2: several subdomains

Group by subdomain, and keep each one flat. A value object sits beside the
service that reads it, so the folder explains both.

Reaching for kind folders here is the common mistake. It scatters one
subdomain's files across three folders and separates each type from its only
reader, which is the pairing the subdomain folder exists to preserve.

### Stage 3: a subdomain over the limit

Only once a single subdomain passes the file limit does it gain kind folders
inside its own folder:

```
ordering/
  models/
  services/
  repositories/
```

Two tests before taking this step, in order:

1. Is the folder one subdomain, or two wearing one name? Two concepts sharing a
   folder is a concept split, and it beats a kind split because it leaves each
   half explaining itself. Check what imports each file: a cluster nothing
   outside it imports is a subdomain waiting to be named.
2. Would the kind folders each stay well under the limit? A models folder that
   lands one file below the cap has bought a directory hop and nothing else.

A concept split is the better answer whenever the first test finds one. Kind
folders are what is left when the subdomain is genuinely one thing and still too
big.

A folder holding one file costs more than it saves, so a subdomain with a single
value object keeps it in the root whatever stage the codebase is in.

## Naming a package, and its entry point

A package is a branch of the tree. Name the branch after the service that owns
it, make that service the entry point, and the name, the entry and the public
surface become three views of one fact.

The test is what crosses the boundary. Count the files inside the package that
something outside imports, once each however many times:

- One entry: name the package after it. The service is the package.
- Two or three, one service plus values it returns: the service is still the
  owner. Those values move out only once they sit in a cycle, or once the entry
  point would shut their readers out.
- Several peers: there is no owner. Keep the plural name. A facade added to
  satisfy the rule has delegation as its only behaviour, which is the wrong
  reason for a class to exist.

An entry point earns its place by declaring something: the service itself, or
the port interfaces a caller codes against. A file whose whole content forwards
other files is a barrel, and it flattens the package rather than closing it.

## Where construction lives

A package cannot have an interior while any file may construct any class. One
package owns that knowledge: the composition root, which is a dependency
injection container written by hand and resolved by the compiler.

Give it a package of its own. It holds no behaviour, and it is the only place
allowed to construct across a boundary, so the rule is positional rather than an
exemption naming one class: a file may reach another package's interior only if
it lives there.

Three things follow:

- Scopes are the container's lifetimes. A field that outlives one unit of work
  and a parameter that does not are different scopes, so let the nesting show it
  rather than leaving it to a comment.
- Live values arrive as a read, not a copy. A scope holding a settings snapshot
  freezes them; holding a function that reads them does not.
- No library. A hand-written root is checked by the compiler, fails at build
  time rather than at resolution time, and reads top to bottom.

## Repositories and models folders

A models folder holds values. A repository holds state that accumulates and
methods that change it, so it sits beside the services that use it however small
it is.

The test is a mutable collection surviving across calls, not the presence of
methods. A value object may answer questions about itself, and a method that
builds a local list inside its own body holds nothing.

## Where this is written down

The stages are general, so they live here rather than in any repo. What belongs
in a repo's own docs is the concrete decision: which folders exist, what each
owns, and the placement test for any boundary two of them could claim.
