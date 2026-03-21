
mkdir "build2/patcher"
mkdir "lib/BIN-Patcher/build"

rm -f build2/extraction-template.json
rm -f build2/extraction.json

python lib/BIN-Patcher/tools/yaml-to-json.py "lib/BIN-Patcher/data/aliases.yaml" "build2/patcher/aliases.json" || goto :error
cp "build2/patcher/aliases.json" "lib/BIN-Patcher/build/aliases.json"

python lib/BIN-Patcher/tools/generate-extraction-template.py "lib/BIN-Patcher/data/extraction-template.yaml" "build2/patcher/extraction-template.json" || goto :error
node lib/BIN-Patcher/sotn extract -b "build/patcher/Castlevania - Symphony of the Night (Track 1).bin" -t "build2/patcher/extraction-template.json" -e "build2/patcher/extraction.json" || goto :error

python lib/BIN-Patcher/tools/generate-extraction-template.py "lib/BIN-Patcher/data/extraction-template.yaml" "build2/patcher/extraction-template.json" --previous "build2/patcher/extraction.json" || goto :error
node lib/BIN-Patcher/sotn extract -b "build/patcher//Castlevania - Symphony of the Night (Track 1).bin" -t "build2/patcher/extraction-template.json" -e "build2/patcher/extraction.json" || goto :error

python lib/BIN-Patcher/tools/generate-extraction-template.py "lib/BIN-Patcher/data/extraction-template.yaml" "build2/patcher/extraction-template.json" --previous "build2/patcher/extraction.json" || goto :error
node lib/BIN-Patcher/sotn extract -b "build/patcher//Castlevania - Symphony of the Night (Track 1).bin" -t "build2/patcher/extraction-template.json" -e "build2/patcher/extraction.json" || goto :error

python lib/BIN-Patcher/tools/generate-extraction-template.py "lib/BIN-Patcher/data/extraction-template.yaml" "build2/patcher/extraction-template.json" --previous "build2/patcher/extraction.json" || goto :error
node lib/BIN-Patcher/sotn extract -b "build/patcher//Castlevania - Symphony of the Night (Track 1).bin" -t "build2/patcher/extraction-template.json" -e "build2/patcher/extraction.json" || goto :error

python lib/BIN-Patcher/tools/post-process-extraction.py "build2/patcher/extraction.json" "build2/patcher/aliases.json" "build2/patcher/extraction-processed.json" || goto :error
python lib/BIN-Patcher/tools/generate-change-dependencies-template.py "lib/BIN-Patcher/data/change-dependencies-template.yaml" "build2/patcher/change-dependencies.json" || goto :error
node lib/BIN-Patcher/sotn alter -s "build2/patcher/extraction-processed.json" -t "build2/patcher/extraction-aliased.json" --aliases "build2/patcher/aliases.json" || goto :error
node lib/BIN-Patcher/sotn alter -s "build2/patcher/extraction-aliased.json" -t "build2/patcher/extraction-masked-aliased.json" --mask "data"

goto :EOF

:error
echo Failed with error #%errorlevel%
exit /b %errorlevel%
