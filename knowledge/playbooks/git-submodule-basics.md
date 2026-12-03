title: Link another repository with git submodules
keywords: git submodule kullanimi, baska depo baglama, submodule guncelleme
1. Add a submodule with git submodule add, pointing at the other repository's URL.
2. Commit the resulting reference, which pins the submodule to a specific commit.
3. Run git submodule update to pull in any new commits from the submodule's own repository.
4. Clone a project with submodules using the --recurse-submodules flag to get everything in one step.
Pitfalls: cloning a repository with submodules using a plain clone command leaves the submodule folders empty until you run the update step separately.
