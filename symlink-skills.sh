#!/bin/bash

# find all '.<agent>/skills' directories, just the first under the .<agent> directory, 
# excluding '.agents/skills',
# cd to them and symlink each skill directory under '.agents/skills' 
# not yet symlinked under '.agents/skills'
# Manually this would be:
# $ <cd to the skill directory>
# $ find ../../.agents/skills -type d -depth 1 -exec ln -s {} \;

project_dir="$(dirname $0)"
project_dir="$(realpath $project_dir)"

cd "$project_dir"

find . -type d -name "skills" ! -path "./.agents/skills" -mindepth 2 -maxdepth 2 | while read skill_dir; do
    cd "$skill_dir"
    find ../../.agents/skills -type d -depth 1 -exec ln -s {} \;
    cd "$project_dir"
done
