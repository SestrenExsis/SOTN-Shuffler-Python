
IF [%1]==[] goto :error
IF [%2]==[] goto :error
IF [%3]==[] goto :error

mkdir "build2/shuffler"

set PRESET=%1
set SKILLSET=%2
set SEED=%3
set BUILD=Migration

@REM python lib/SOTN-Patcher/src/sotn_extractor.py "build/patcher/Castlevania - Symphony of the Night (Track 1).bin" "build/patcher" || goto :error
@REM python lib/SOTN-Patcher/src/sotn_patcher.py "build/patcher" || goto :error
@REM python lib/SOTN-Patcher/src/sotn_ppf.py "build/patcher" --data="lib/SOTN-Patcher/data" || goto :error
python src/shuffler.py "presets/%PRESET%.yaml" "data/solver/stage_validations.yaml" --output="build/shuffler/current-seed.json" --seed=%SEED% --skillset=%SKILLSET% || goto :error

python tools/migrate_patch_from_python_to_js.py "build/shuffler/current-seed.json" "build2/shuffler/current-seed.json" "build2\patcher\aliases.json" || goto :error

node lib/BIN-Patcher/sotn alter -s "build2/patcher/extraction-masked-aliased.json" -t "build2/patcher/current-patch.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/assign-power-of-wolf-relic-a-unique-id.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/clock-hands-display-minutes-and-seconds.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/customize-map-colors.json"
@REM node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/customize-music.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/enable-debug-mode.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/fix-boss-scylla.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/normalize-abandoned-mine.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/normalize-alchemy-laboratory.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/normalize-castle-entrance.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/normalize-clock-tower.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/normalize-long-library.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/normalize-marble-gallery.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/normalize-olroxs-quarters.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/normalize-underground-caverns.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "lib/BIN-Patcher/patches/simplify-gear-puzzle.json"

node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "build2/shuffler/current-seed.json"
node lib/BIN-Patcher/sotn patch -p "build2/patcher/current-patch.json" -c "build2/patcher/change-dependencies.json"
node lib/BIN-Patcher/sotn ppf   -p "build2/patcher/current-patch.json" -t "build2/patcher/current-patch.ppf"

goto :EOF

:error
echo Failed with error #%errorlevel%
exit /b %errorlevel%
