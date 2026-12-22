import LeanChecker

/- Local audit driver only. This file is kept outside the proof import graph.
   Invoke the installed leanchecker's replayFromImports directly on one named
   module to avoid recursively scanning every directory of the search path. -/
open Lean

#eval show IO Unit from do
  let some name ← IO.getEnv "GREEN14_REPLAY_MODULE"
    | throw <| IO.userError "No module was selected"
  if name.isEmpty || !(name.toList.all Char.isAlphanum) then
    throw <| IO.userError "Invalid module"
  replayFromImports name.toName
  IO.println s!"replaying {name}"
