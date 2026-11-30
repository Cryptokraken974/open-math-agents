import Lean.Replay

open Lean

/-- Traverse proof terms and declaration types, including whole mutual inductive blocks. -/
partial def collect (env : Environment) (todo : List Name)
    (seen : Std.HashMap Name ConstantInfo) : IO (Std.HashMap Name ConstantInfo) := do
  match todo with
  | [] => return seen
  | name :: rest =>
    if seen.contains name then return ← collect env rest seen
    let some ci := env.find? name | throw (IO.userError s!"Unknown dependency {name}")
    if ci.isUnsafe || ci.isPartial then
      throw (IO.userError s!"Non-total dependency {name}")
    let extra := match ci with
      | .inductInfo v => v.all ++ v.ctors
      | .ctorInfo v => [v.induct]
      | .recInfo v => v.all
      | .quotInfo _ => [`Eq]
      | _ => []
    let next := ci.getUsedConstantsAsSet.foldl (fun a x => x :: a) (extra ++ rest)
    collect env next (seen.insert name ci)

unsafe def main (args : List String) : IO Unit := do
  let [modName,declName] := args | throw (IO.userError "Expected module and declaration")
  initSearchPath (← findSysroot)
  withImportModules #[{module := modName.toName}] {} fun env => do
    let deps ← collect env [declName.toName] {}
    IO.println s!"{deps.size} transitive declarations in {declName}"
    let axioms := deps.toList.filterMap fun (n,c) => if c.isAxiom then some n else none
    IO.println s!"axioms {axioms}"
    for n in axioms do
      unless [`propext,`Classical.choice,`Quot.sound].contains n do
        throw (IO.userError s!"Unexpected axiom {n}")
    let check ← (← mkEmptyEnvironment).replay deps
    unless (check.toKernelEnv.find? declName.toName).isSome do throw (IO.userError "Theorem missing")
    IO.println s!"Verified {declName} from its transitive closure in an empty kernel environment."
