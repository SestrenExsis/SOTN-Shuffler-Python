
# External libraries
import argparse
import json
import os

stages = {
    'abandonedMine': {
        'name': 'Abandoned Mine',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'bend': 'Bend',
            'cerberusRoom': 'Cerberus Room',
            'demonSwitch': 'Crumbling Stairwells With Demon Switch',
            'lowerStairwell': 'Crumbling Stairwells With Mushrooms',
            'demonCard': 'Demon Card Room',
            'triggerTeleporterToCatacombs': 'Fake Room with Teleporter to Catacombs',
            'triggerTeleporterToUndergroundCaverns': 'Fake Room with Teleporter to Underground Caverns',
            'triggerTeleporterToWarpRooms': 'Fake Room with Teleporter to Warp Rooms',
            'fourWayIntersection': 'Four-Way Intersection',
            'karmaCoinRoom': 'Karma Coin Room',
            'loadingRoomToCatacombs': 'Loading Room to Catacombs',
            'loadingRoomToUndergroundCaverns': 'Loading Room to Underground Caverns',
            'loadingRoomToWarpRooms': 'Loading Room to Warp Rooms',
            'peanutsRoom': 'Peanuts Room',
            'saveRoom': 'Save Room A',
            'snakeColumn': 'Snake Column',
            'venusWeedRoom': 'Venus Weed Room',
            'wellLitSkullRoom': 'Well-Lit Skull Room',
            'wolfsHeadColumn': "Wolf's Head Column",
        }
    },
    'alchemyLaboratory': {
        'name': 'Alchemy Laboratory',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'batCardRoom': 'Bat Card Room',
            'bloodyZombieHallway': 'Bloody Zombie Hallway',
            'blueDoorHallway': 'Blue Door Hallway',
            'boxPuzzleRoom': 'Box Puzzle Room',
            'cannonRoom': 'Cannon Room',
            'clothCapeRoom': 'Cloth Cape Room',
            'corridorToElevator': 'Corridor to Elevator',
            'elevatorShaft': 'Elevator Shaft',
            'emptyZigZagRoom': 'Empty Zig Zag Room',
            'entryway': 'Entryway',
            'exitToMarbleGallery': 'Exit to Marble Gallery',
            'exitToRoyalChapel': 'Exit to Royal Chapel',
            'triggerTeleporterToCastleEntrance': 'Fake Room with Teleporter to Castle Entrance',
            'triggerTeleporterToMarbleGallery': 'Fake Room with Teleporter to Marble Gallery',
            'triggerTeleporterToRoyalChapel': 'Fake Room with Teleporter to Royal Chapel',
            'glassVats': 'Glass Vats',
            'heartMaxUpRoom': 'Heart Max-Up Room',
            'loadingRoomToCastleEntrance': 'Loading Room to Castle Entrance',
            'loadingRoomToMarbleGallery': 'Loading Room to Marble Gallery',
            'loadingRoomToRoyalChapel': 'Loading Room to Royal Chapel',
            'redSkeletonLiftRoom': 'Red Skeleton Lift Room',
            'saveRoomA': 'Save Room A',
            'saveRoomB': 'Save Room B',
            'saveRoomC': 'Save Room C',
            'secretLifeMaxUpRoom': 'Secret Life Max-Up Room',
            'shortZigZagRoom': 'Short Zig Zag Room',
            'skillOfWolfRoom': 'Skill of Wolf Room',
            'slograAndGaibonRoom': 'Slogra and Gaibon Room',
            'sunglassesRoom': 'Sunglasses Room',
            'tallSpittleboneRoom': 'Tall Spittlebone Room',
            'tallZigZagRoom': 'Tall Zig Zag Room',
            'tetrominoRoom': 'Tetromino Room',
        }
    },
    'castleCenter': {
        'name': 'Castle Center',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'centerCube': 'Center Cube',
            'elevatorShaft': 'Elevator Shaft',
            'triggerTeleporterToBO6': 'Fake Room with Teleporter to BO6',
            'triggerTeleporterToMarbleGallery': 'Fake Room with Teleporter to Marble Gallery',
            'unknownRoomId02': 'Unknown Room ID 02',
        }
    },
    'castleEntrance': {
        'name': 'Castle Entrance',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'afterDrawbridge': 'After Drawbridge',
            'atticEntrance': 'Attic Entrance',
            'atticHallway': 'Attic Hallway',
            'atticStaircase': 'Attic Staircase',
            'cubeOfZoeRoom': 'Cube of Zoe Room',
            'dropUnderPortcullis': 'Drop Under Portcullis',
            'triggerTeleporterToAlchemyLaboratory': 'Fake Room with Teleporter to Alchemy Laboratory',
            'triggerTeleporterToMarbleGallery': 'Fake Room with Teleporter to Marble Gallery',
            'triggerTeleporterToUndergroundCaverns': 'Fake Room with Teleporter to Underground Caverns',
            'triggerTeleporterToWarpRooms': 'Fake Room with Teleporter to Warp Rooms',
            'forestCutscene': 'Forest Cutscene',
            'gargoyleRoom': 'Gargoyle Room',
            'heartMaxUpRoom': 'Heart Max-Up Room',
            'holyMailRoom': 'Holy Mail Room',
            'jewelSwordRoom': 'Jewel Sword Room',
            'lifeMaxUpRoom': 'Life Max-Up Room',
            'loadingRoomToAlchemyLaboratory': 'Loading Room to Alchemy Laboratory',
            'loadingRoomToMarbleGallery': 'Loading Room to Marble Gallery',
            'loadingRoomToUndergroundCaverns': 'Loading Room to Underground Caverns',
            'loadingRoomToWarpRooms': 'Loading Room to Warp Rooms',
            'meetingRoomWithDeath': 'Meeting Room With Death',
            'mermanRoom': 'Merman Room',
            'saveRoomA': 'Save Room A',
            'saveRoomB': 'Save Room B',
            'saveRoomC': 'Save Room C',
            'shortcutToUndergroundCaverns': 'Shortcut to Underground Caverns',
            'shortcutToWarpRooms': 'Shortcut to Warp Rooms',
            'stairwellAfterDeath': 'Stairwell After Death',
            'unknownRoom19': 'Unknown Room 19',
            'unknownRoom20': 'Unknown Room 20',
            'wargHallway': 'Warg Hallway',
            'zombieHallway': 'Zombie Hallway',
        }
    },
    'castleEntranceRevisited': {
        'name': 'Castle Entrance Revisited',
        'scope': {
            'teleporters',
        },
        'rooms': {
            'afterDrawbridge': 'After Drawbridge',
            'atticEntrance': 'Attic Entrance',
            'atticHallway': 'Attic Hallway',
            'atticStaircase': 'Attic Staircase',
            'cubeOfZoeRoom': 'Cube of Zoe Room',
            'dropUnderPortcullis': 'Drop Under Portcullis',
            'triggerTeleporterToAlchemyLaboratory': 'Fake Room with Teleporter to Alchemy Laboratory',
            'triggerTeleporterToMarbleGallery': 'Fake Room with Teleporter to Marble Gallery',
            'triggerTeleporterToUndergroundCaverns': 'Fake Room with Teleporter to Underground Caverns',
            'triggerTeleporterToWarpRooms': 'Fake Room with Teleporter to Warp Rooms',
            'gargoyleRoom': 'Gargoyle Room',
            'heartMaxUpRoom': 'Heart Max-Up Room',
            'holyMailRoom': 'Holy Mail Room',
            'jewelSwordRoom': 'Jewel Sword Room',
            'lifeMaxUpRoom': 'Life Max-Up Room',
            'loadingRoomToAlchemyLaboratory': 'Loading Room to Alchemy Laboratory',
            'loadingRoomToMarbleGallery': 'Loading Room to Marble Gallery',
            'loadingRoomToUndergroundCaverns': 'Loading Room to Underground Caverns',
            'loadingRoomToWarpRooms': 'Loading Room to Warp Rooms',
            'meetingRoomWithDeath': 'Meeting Room With Death',
            'mermanRoom': 'Merman Room',
            'saveRoomA': 'Save Room A',
            'saveRoomB': 'Save Room B',
            'saveRoomC': 'Save Room C',
            'shortcutToUndergroundCaverns': 'Shortcut to Underground Caverns',
            'shortcutToWarpRooms': 'Shortcut to Warp Rooms',
            'stairwellAfterDeath': 'Stairwell After Death',
            'wargHallway': 'Warg Hallway',
            'zombieHallway': 'Zombie Hallway',
        }
    },
    'castleKeep': {
        'name': 'Castle Keep',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'bend': 'Bend',
            'dualPlatforms': 'Dual Platforms',
            'triggerTeleporterToClockTower': 'Fake Room with Teleporter to Clock Tower',
            'triggerTeleporterToRoyalChapel': 'Fake Room with Teleporter to Royal Chapel',
            'triggerTeleporterToWarpRooms': 'Fake Room with Teleporter to Warp Rooms',
            'falchionRoom': 'Falchion Room',
            'ghostCardRoom': 'Ghost Card Room',
            'keepArea': 'Keep Area',
            'lionTorchPlatform': 'Lion Torch Platform',
            'loadingRoomToClockTower': 'Loading Room to Clock Tower',
            'loadingRoomToRoyalChapel': 'Loading Room to Royal Chapel',
            'loadingRoomToWarpRooms': 'Loading Room to Warp Rooms',
            'lowerAttic': 'Lower Attic',
            'saveRoomA': 'Save Room A',
            'tyrfingRoom': 'Tyrfing Room',
            'upperAttic': 'Upper Attic',
        }
    },
    'catacombs': {
        'name': 'Catacombs',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'ballroomMaskRoom': 'Ballroom Mask Room',
            'boneArkRoom': 'Bone Ark Room',
            'catEyeCircletRoom': 'Cat-Eye Circlet Room',
            'exitToAbandonedMine': 'Exit to Abandoned Mine',
            'triggerTeleporterToAbandonedMine': 'Fake Room with Teleporter to Abandoned Mine',
            'granfaloonsLair': "Granfaloon's Lair",
            'hellfireBeastRoom': 'Hellfire Beast Room',
            'icebrandRoom': 'Icebrand Room',
            'leftLavaPath': 'Left Lava Path',
            'loadingRoomToAbandonedMine': 'Loading Room to Abandoned Mine',
            'mormegilRoom': 'Mormegil Room',
            'pitchBlackSpikeMaze': 'Pitch Black Spike Maze',
            'rightLavaPath': 'Right Lava Path',
            'roomId00': 'Room ID 00',
            'roomId02': 'Room ID 02',
            'roomId04': 'Room ID 04',
            'roomId05': 'Room ID 05',
            'roomId14': 'Room ID 14',
            'roomId19': 'Room ID 19',
            'roomId20': 'Room ID 20',
            'roomId21': 'Room ID 21',
            'roomId22': 'Room ID 22',
            'roomId23': 'Room ID 23',
            'roomId25': 'Room ID 25',
            'roomId26': 'Room ID 26',
            'saveRoomA': 'Save Room A',
            'saveRoomB': 'Save Room B',
            'smallGremlinRoom': 'Small Gremlin Room',
            'spikeBreakerRoom': 'Spike Breaker Room',
            'walkArmorRoom': 'Walk Armor Room',
        }
    },
    'clockTower': {
        'name': 'Clock Tower',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'belfry': 'Belfry',
            'exitToCourtyard': 'Exit to Courtyard',
            'triggerTeleporterToCastleKeep': 'Fake Room with Teleporter to Castle Keep',
            'triggerTeleporterToOuterWall': 'Fake Room with Teleporter to Outer Wall',
            'fireOfBatRoom': 'Fire of Bat Room',
            'healingMailRoom': 'Healing Mail Room',
            'hiddenArmory': 'Hidden Armory',
            'karasumansRoom': "Karasuman's Room",
            'leftGearRoom': 'Left Gear Room',
            'loadingRoomToCastleKeep': 'Loading Room to Castle Keep',
            'loadingRoomToOuterWall': 'Loading Room to Outer Wall',
            'openCourtyard': 'Open Courtyard',
            'pathToKarasuman': 'Path to Karasuman',
            'pendulumRoom': 'Pendulum Room',
            'rightGearRoom': 'Right Gear Room',
            'spire': 'Spire',
            'stairwellToOuterWall': 'Stairwell to Outer Wall',
        }
    },
    'colosseum': {
        'name': 'Colosseum',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'arena': 'Arena',
            'bladeMasterRoom': 'Blade Master Room',
            'bloodCloakRoom': 'Blood Cloak Room',
            'bottomOfElevatorShaft': 'Bottom of Elevator Shaft',
            'triggerTeleporterToOlroxsQuarters': "Fake Room with Teleporter to Olrox's Quarters",
            'triggerTeleporterToRoyalChapel': 'Fake Room with Teleporter to Royal Chapel',
            'fountainRoom': 'Fountain Room',
            'holySwordRoom': 'Holy Sword Room',
            'leftSideArmory': 'Left-Side Armory',
            'loadingRoomToOlroxsQuarters': "Loading Room to Olrox's Quarters",
            'loadingRoomToRoyalChapel': 'Loading Room to Royal Chapel',
            'passagewayBetweenArenaAndRoyalChapel': 'Passageway Between Arena and Royal Chapel',
            'rightSideArmory': 'Right-Side Armory',
            'saveRoomA': 'Save Room A',
            'saveRoomB': 'Save Room B',
            'spiralStaircases': 'Spiral Staircases',
            'topOfElevatorShaft': 'Top of Elevator Shaft',
            'topOfLeftSpiralStaircase': 'Top of Left Spiral Staircase',
            'topOfRightSpiralStaircase': 'Top of Right Spiral Staircase',
            'valhallaKnightRoom': 'Valhalla Knight Room',
        }
    },
    'longLibrary': {
        'name': 'Long Library',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'dhuronAndFleaArmorRoom': 'Dhuron and Flea Armor Room',
            'dhuronAndFleaManRoom': 'Dhuron and Flea Man Room',
            'exitToOuterWall': 'Exit to Outer Wall',
            'faerieCardRoom': 'Faerie Card Room',
            'triggerTeleporterToOuterWall': 'Fake Room with Teleporter to Outer Wall',
            'fleaManRoom': 'Flea Man Room',
            'footOfStaircase': 'Foot of Staircase',
            'holyRodRoom': 'Holy Rod Room',
            'lesserDemonArea': 'Lesser Demon Area',
            'loadingRoomToOuterWall': 'Loading Room to Outer Wall',
            'outsideShop': 'Outside Shop',
            'saveRoomA': 'Save Room A',
            'secretBookcaseRoom': 'Secret Bookcase Room',
            'shop': 'Shop',
            'spellbookArea': 'Spellbook Area',
            'threeLayerRoom': 'Three Layer Room',
        }
    },
    'marbleGallery': {
        'name': 'Marble Gallery',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'alucartRoom': 'Alucart Room',
            'beneathDropoff': 'Beneath Dropoff',
            'beneathLeftTrapdoor': 'Beneath Left Trapdoor',
            'beneathRightTrapdoor': 'Beneath Right Trapdoor',
            'blueDoorRoom': 'Blue Door Room',
            'clockRoom': 'Clock Room',
            'dropoff': 'Dropoff',
            'elevatorRoom': 'Elevator Room',
            'emptyRoom': 'Empty Room',
            'entrance': 'Entrance',
            'triggerTeleporterToAlchemyLaboratory': 'Fake Room with Teleporter to Alchemy Laboratory',
            'triggerTeleporterToCastleCenter': 'Fake Room with Teleporter to Castle Center',
            'triggerTeleporterToCastleEntrance': 'Fake Room with Teleporter to Castle Entrance',
            'triggerTeleporterToOlroxsQuarters': "Fake Room with Teleporter to Olrox's Quarters",
            'triggerTeleporterToOuterWall': 'Fake Room with Teleporter to Outer Wall',
            'triggerTeleporterToUndergroundCaverns': 'Fake Room with Teleporter to Underground Caverns',
            'gravityBootsRoom': 'Gravity Boots Room',
            'leftOfClockRoom': 'Left of Clock Room',
            'loadingRoomToAlchemyLaboratory': 'Loading Room to Alchemy Laboratory',
            'loadingRoomToCastleEntrance': 'Loading Room to Castle Entrance',
            'loadingRoomToOlroxsQuarters': "Loading Room to Olrox's Quarters",
            'loadingRoomToOuterWall': 'Loading Room to Outer Wall',
            'loadingRoomToUndergroundCaverns': 'Loading Room to Underground Caverns',
            'longHallway': 'Long Hallway',
            'ouijaTableStairway': 'Ouija Table Stairway',
            'pathwayAfterLeftStatue': 'Pathway After Left Statue',
            'pathwayAfterRightStatue': 'Pathway After Right Statue',
            'powerUpRoom': 'Power-Up Room',
            'rightOfClockRoom': 'Right of Clock Room',
            'sShapedHallways': 'S-Shaped Hallways',
            'saveRoomA': 'Save Room A',
            'saveRoomB': 'Save Room B',
            'slingerStaircase': 'Slinger Staircase',
            'spiritOrbRoom': 'Spirit Orb Room',
            'stainedGlassCorner': 'Stained Glass Corner',
            'stairwellToUndergroundCaverns': 'Stairwell to Underground Caverns',
            'stopwatchRoom': 'Stopwatch Room',
            'tallStainedGlassWindows': 'Tall Stained Glass Windows',
            'threePaths': 'Three Paths',
        }
    },
    'olroxsQuarters': {
        'name': "Olrox's Quarters",
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'bottomOfStairwell': 'Bottom of Stairwell',
            'catwalkCrypt': 'Catwalk Crypt',
            'echoOfBatRoom': 'Echo of Bat Room',
            'emptyCells': 'Empty Cells',
            'emptyRoom': 'Empty Room',
            'triggerTeleporterToColosseum': 'Fake Room with Teleporter to Colosseum',
            'triggerTeleporterToMarbleGallery': 'Fake Room with Teleporter to Marble Gallery',
            'triggerTeleporterToRoyalChapel': 'Fake Room with Teleporter to Royal Chapel',
            'triggerTeleporterToWarpRooms': 'Fake Room with Teleporter to Warp Rooms',
            'garnetRoom': 'Garnet Room',
            'grandStaircase': 'Grand Staircase',
            'hammerAndBladeRoom': 'Hammer and Blade Room',
            'loadingRoomToColosseum': 'Loading Room to Colosseum',
            'loadingRoomToMarbleGallery': 'Loading Room to Marble Gallery',
            'loadingRoomToRoyalChapel': 'Loading Room to Royal Chapel',
            'loadingRoomToWarpRooms': 'Loading Room to Warp Rooms',
            'narrowHallwayToOlrox': 'Narrow Hallway to Olrox',
            'olroxsRoom': "Olrox's Room",
            'openCourtyard': 'Open Courtyard',
            'prison': 'Prison',
            'saveRoomA': 'Save Room A',
            'secretOnyxRoom': 'Secret Onyx Room',
            'skelerangRoom': 'Skelerang Room',
            'swordCardRoom': 'Sword Card Room',
            'tallShaft': 'Tall Shaft',
        }
    },
    'outerWall': {
        'name': 'Outer Wall',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'blueAxeKnightRoom': 'Blue Axe Knight Room',
            'doppelgangerRoom': 'Doppelganger Room',
            'elevatorShaftRoom': 'Elevator Shaft Room',
            'exitToClockTower': 'Exit to Clock Tower',
            'exitToMarbleGallery': 'Exit to Marble Gallery',
            'triggerTeleporterToClockTower': 'Fake Room with Teleporter to Clock Tower',
            'triggerTeleporterToLongLibrary': 'Fake Room with Teleporter to Long Library',
            'triggerTeleporterToMarbleGallery': 'Fake Room with Teleporter to Marble Gallery',
            'triggerTeleporterToWarpRooms': 'Fake Room with Teleporter to Warp Rooms',
            'garlicRoom': 'Garlic Room',
            'garnetVaseRoom': 'Garnet Vase Room',
            'gladiusRoom': 'Gladius Room',
            'jewelKnucklesRoom': 'Jewel Knuckles Room',
            'loadingRoomToClockTower': 'Loading Room to Clock Tower',
            'loadingRoomToLongLibrary': 'Loading Room to Long Library',
            'loadingRoomToMarbleGallery': 'Loading Room to Marble Gallery',
            'loadingRoomToWarpRooms': 'Loading Room to Warp Rooms',
            'lowerMedusaRoom': 'Lower Medusa Room',
            'saveRoomA': 'Save Room A',
            'saveRoomB': 'Save Room B',
            'secretPlatformRoom': 'Secret Platform Room',
            'telescopeRoom': 'Telescope Room',
            'topOfOuterWall': 'Top of Outer Wall',
        }
    },
    'royalChapel': {
        'name': 'Royal Chapel',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'chapelStaircase': 'Chapel Staircase',
            'confessionalBooth': 'Confessional Booth',
            'emptyRoom': 'Empty Room',
            'triggerTeleporterToAlchemyLaboratory': 'Fake Room with Teleporter to Alchemy Laboratory',
            'triggerTeleporterToCastleKeep': 'Fake Room with Teleporter to Castle Keep',
            'triggerTeleporterToColosseum': 'Fake Room with Teleporter to Colosseum',
            'triggerTeleporterToOlroxsQuarters': "Fake Room with Teleporter to Olrox's Quarters",
            'gogglesRoom': 'Goggles Room',
            'hippogryphRoom': 'Hippogryph Room',
            'leftTower': 'Left Tower',
            'loadingRoomToAlchemyLaboratory': 'Loading Room to Alchemy Laboratory',
            'loadingRoomToCastleKeep': 'Loading Room to Castle Keep',
            'loadingRoomToColosseum': 'Loading Room to Colosseum',
            'loadingRoomToOlroxsQuarters': "Loading Room to Olrox's Quarters",
            'middleTower': 'Middle Tower',
            'nave': 'Nave',
            'pushingStatueShortcut': 'Pushing Statue Shortcut',
            'rightTower': 'Right Tower',
            'saveRoomA': 'Save Room A',
            'saveRoomB': 'Save Room B',
            'silverRingRoom': 'Silver Ring Room',
            'spikeHallway': 'Spike Hallway',
            'statueLedge': 'Statue Ledge',
            'walkwayBetweenTowers': 'Walkway Between Towers',
            'walkwayLeftOfHippogryph': 'Walkway Left of Hippogryph',
            'walkwayRightOfHippogryph': 'Walkway Right of Hippogryph',
        }
    },
    'undergroundCaverns': {
        'name': 'Underground Caverns',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'bandannaRoom': 'Bandanna Room',
            'claymoreStairwell': 'Claymore Stairwell',
            'crystalBend': 'Crystal Bend',
            'crystalCloakRoom': 'Crystal Cloak Room',
            'dKBridge': 'DK Bridge',
            'dKButton': 'DK Button',
            'exitToAbandonedMine': 'Exit to Abandoned Mine',
            'exitToCastleEntrance': 'Exit to Castle Entrance',
            'triggerTeleporterToAbandonedMine': 'Fake Room with Teleporter to Abandoned Mine',
            'triggerTeleporterToBossSuccubus': 'Fake Room with Teleporter to Boss - Succubus',
            'triggerTeleporterToCastleEntrance': 'Fake Room with Teleporter to Castle Entrance',
            'triggerTeleporterToMarbleGallery': 'Fake Room with Teleporter to Marble Gallery',
            'falseSaveRoom': 'False Save Room',
            'hiddenCrystalEntrance': 'Hidden Crystal Entrance',
            'holySymbolRoom': 'Holy Symbol Room',
            'iceFloeRoom': 'Ice Floe Room',
            'leftFerrymanRoute': 'Left Ferryman Route',
            'loadingRoomToAbandonedMine': 'Loading Room to Abandoned Mine',
            'loadingRoomToCastleEntrance': 'Loading Room to Castle Entrance',
            'loadingRoomToMarbleGallery': 'Loading Room to Marble Gallery',
            'longDrop': 'Long Drop',
            'mealTicketsAndMoonstoneRoom': 'Meal Tickets and Moonstone Room',
            'mermanStatueRoom': 'Merman Statue Room',
            'pentagramRoom': 'Pentagram Room',
            'plaqueRoomWithBreakableWall': 'Plaque Room With Breakable Wall',
            'plaqueRoomWithLifeMaxUp': 'Plaque Room With Life Max-Up',
            'rightFerrymanRoute': 'Right Ferryman Route',
            'risingWaterRoom': 'Rising Water Room',
            'roomId09': 'Room ID 09',
            'roomId10': 'Room ID 10',
            'roomId11': 'Room ID 11',
            'roomId12': 'Room ID 12',
            'roomId18': 'Room ID 18',
            'roomId19': 'Room ID 19',
            'saveRoomA': 'Save Room A',
            'saveRoomB': 'Save Room B',
            'saveRoomC': 'Save Room C',
            'scyllaRoom': 'Scylla Room',
            'scyllaWyrmRoom': 'Scylla Wyrm Room',
            'smallStairwell': 'Small Stairwell',
            'tallStairwell': 'Tall Stairwell',
            'waterfall': 'Waterfall',
        }
    },
    'warpRooms': {
        'name': 'Warp Rooms',
        'scope': {
            'rooms',
            'teleporters',
        },
        'rooms': {
            'triggerTeleporterToAbandonedMine': 'Fake Room with Teleporter to Abandoned Mine',
            'triggerTeleporterToCastleEntrance': 'Fake Room with Teleporter to Castle Entrance',
            'triggerTeleporterToCastleKeep': 'Fake Room with Teleporter to Castle Keep',
            'triggerTeleporterToOlroxsQuarters': "Fake Room with Teleporter to Olrox's Quarters",
            'triggerTeleporterToOuterWall': 'Fake Room with Teleporter to Outer Wall',
            'loadingRoomToAbandonedMine': 'Loading Room to Abandoned Mine',
            'loadingRoomToCastleEntrance': 'Loading Room to Castle Entrance',
            'loadingRoomToCastleKeep': 'Loading Room to Castle Keep',
            'loadingRoomToOlroxsQuarters': "Loading Room to Olrox's Quarters",
            'loadingRoomToOuterWall': 'Loading Room to Outer Wall',
            'warpRoomToAbandonedMine': 'Warp Room to Abandoned Mine',
            'warpRoomToCastleEntrance': 'Warp Room to Castle Entrance',
            'warpRoomToCastleKeep': 'Warp Room to Castle Keep',
            'warpRoomToOlroxsQuarters': "Warp Room to Olrox's Quarters",
            'warpRoomToOuterWall': 'Warp Room to Outer Wall',
        }
    },
}

enemy_groups = {
    'Axe Knight, Type A': ('axeKnightA', ),
    'Axe Knight, Type B': ('axeKnightB', ),
    'Blue Venus Weed': ('blueVenusWeed', 'blueVenusWeedFinalForm'),
    'Bone Ark': ('boneArk', 'boneArk2'),
    'Cave Troll': ('caveTroll', ),
    'Cloaked Knight': ('cloakedKnight', ),
    'Corner Guard': ('cornerGuard', ),
    'Corpseweed': ('corpseweed', 'corpseweed2'),
    'Ctulhu': ('ctulhu', ),
    'Flying Zombie': ('flyingZombie', 'flyingZombie2'),
    'Medusa Head': ('medusaHead', 'medusaHeadGolden'),
    'Merman': ('mermanTypeA', 'mermanTypeB'),
    'Spectral Sword, Type A': ('spectralSwordTypeA', 'spectralSwordTypeA2'),
    'Venus Weed': ('venusWeed', 'venusWeedFinalForm'),
}

unique_item_drops = {
    'Location - Castle Entrance, After Drawbridge (Life Max-Up)': ('castleEntrance', 'dropLifeMaxUp1'),
    'Location - Castle Entrance, Life Max-Up Room (Life Max-Up)': ('castleEntrance', 'dropLifeMaxUp2'),
    'Location - Castle Entrance, Shortcut to Underground Caverns (Life Max-Up)': ('castleEntrance', 'dropLifeMaxUp3'),
    'Location - Castle Entrance, Heart Max-Up Room (Heart Max-Up)': ('castleEntrance', 'dropHeartMaxUp1'),
    'Location - Castle Entrance, Shortcut to Warp Rooms (Heart Max-Up)': ('castleEntrance', 'dropHeartMaxUp2'),
    'Location - Catacombs, Ballroom Mask Room (Heart Max-Up)': ('catacombs', 'dropHeartMaxUp1'),
    'Location - Catacombs, Room ID 19 (Heart Max-Up)': ('catacombs', 'dropHeartMaxUp2'),
    'Location - Marble Gallery, Pathway After Right Statue (Heart Max-Up)': ('marbleGallery', 'dropHeartMaxUp1'),
    'Location - Marble Gallery, Power-Up Room (Heart Max-Up)': ('marbleGallery', 'dropHeartMaxUp2'),
    'Location - Marble Gallery, Pathway After Left Statue (Life Max-Up)': ('marbleGallery', 'dropLifeMaxUp1'),
    'Location - Marble Gallery, Power-Up Room (Life Max-Up)': ('marbleGallery', 'dropLifeMaxUp2'),
    'Location - Marble Gallery, Gravity Boots Room (Hammer)': ('marbleGallery', 'dropHammer1'),
    'Location - Marble Gallery, Spirit Orb Room (Hammer)': ('marbleGallery', 'dropHammer2'),
    'Location - Reverse Caverns, Item Drop 1 (Shiitake)': ('reverseCaverns', 'dropShiitake1'),
    'Location - Reverse Caverns, Item Drop 3 (Shiitake)': ('reverseCaverns', 'dropShiitake2'),
    'Location - Reverse Caverns, Item Drop 9 (Shiitake)': ('reverseCaverns', 'dropShiitake3'),
    'Location - Reverse Caverns, Item Drop 10 (Shiitake)': ('reverseCaverns', 'dropShiitake4'),
    'Location - Reverse Caverns, Item Drop 16 (Meal Ticket)': ('reverseCaverns', 'dropMealTicket1'),
    'Location - Reverse Caverns, Item Drop 17 (Meal Ticket)': ('reverseCaverns', 'dropMealTicket2'),
    'Location - Reverse Caverns, Item Drop 18 (Meal Ticket)': ('reverseCaverns', 'dropMealTicket3'),
    'Location - Reverse Caverns, Item Drop 19 (Meal Ticket)': ('reverseCaverns', 'dropMealTicket4'),
    'Location - Reverse Caverns, Item Drop 20 (Meal Ticket)': ('reverseCaverns', 'dropMealTicket5'),
    'Location - Reverse Caverns, Item Drop 14 (Zircon)': ('reverseCaverns', 'dropZircon1'),
    'Location - Reverse Caverns, Item Drop 21 (Zircon)': ('reverseCaverns', 'dropZircon2'),
    'Location - Reverse Caverns, Item Drop 6 (Life Max-Up)': ('reverseCaverns', 'dropLifeMaxUp1'),
    'Location - Reverse Caverns, Item Drop 12 (Life Max-Up)': ('reverseCaverns', 'dropLifeMaxUp2'),
    'Location - Reverse Caverns, Item Drop 7 (Heart Max-Up)': ('reverseCaverns', 'dropHeartMaxUp1'),
    'Location - Reverse Caverns, Item Drop 15 (Heart Max-Up)': ('reverseCaverns', 'dropHeartMaxUp2'),
    'Location - Underground Caverns, DK Bridge (Life Max-Up)': ('undergroundCaverns', 'dropLifeMaxUp1'),
    'Location - Underground Caverns, Ice Floe Room (Life Max-Up)': ('undergroundCaverns', 'dropLifeMaxUp2'),
    'Location - Underground Caverns, Plaque Room With Life Max-Up (Life Max-Up)': ('undergroundCaverns', 'dropLifeMaxUp3'),
    'Location - Underground Caverns, Right Ferryman Route (Life Max-Up)': ('undergroundCaverns', 'dropLifeMaxUp4'),
    'Location - Underground Caverns, Room ID 18 (Life Max-Up)': ('undergroundCaverns', 'dropLifeMaxUp5'),
    'Location - Underground Caverns, Exit to Castle Entrance (Shiitake)': ('undergroundCaverns', 'dropShiitake1'),
    'Location - Underground Caverns, Ice Floe Room (Shiitake)': ('undergroundCaverns', 'dropShiitake2'),
    'Location - Underground Caverns, Tall Stairwell (Shiitake)': ('undergroundCaverns', 'dropShiitake3'),
    'Location - Underground Caverns, Waterfall (Shiitake)': ('undergroundCaverns', 'dropShiitake4'),
    'Location - Underground Caverns, Ice Floe Room (Toadstool)': ('undergroundCaverns', 'dropToadstool1'),
    'Location - Underground Caverns, Waterfall (Toadstool)': ('undergroundCaverns', 'dropToadstool2'),
    'Location - Underground Caverns, DK Bridge (Heart Max-Up)': ('undergroundCaverns', 'dropHeartMaxUp1'),
    'Location - Underground Caverns, Plaque Room With Breakable Wall and Left Ferryman Route (Heart Max-Up)': ('undergroundCaverns', 'dropHeartMaxUp2'),
    # 'Location - XXX, YYY (ZZZ)': ('xxx', 'zzz'),
}

major_locations = {
    # (default_entity_type, param_if_item, drop_property_if_item)
    'Location - Abandoned Mine, Demon Card Room (Demon Card)': {
        'Relic': {
            'stages.abandonedMine.entities.horizontal.relicDemonCard.entityTypeId=': 11,
            'stages.abandonedMine.entities.horizontal.relicDemonCard.params=': '=RELICID',
            'stages.abandonedMine.entities.vertical.relicDemonCard.entityTypeId=': 11,
            'stages.abandonedMine.entities.vertical.relicDemonCard.params=': '=RELICID',
        },
        'Item': {
            'stages.abandonedMine.entities.horizontal.relicDemonCard.entityTypeId=': 12,
            'stages.abandonedMine.entities.horizontal.relicDemonCard.params=': 2,
            'stages.abandonedMine.entities.vertical.relicDemonCard.entityTypeId=': 12,
            'stages.abandonedMine.entities.vertical.relicDemonCard.params=': 2,
            'stages.abandonedMine.constants.uniqueItemDrops.dropUnusedItem=': '=ITEMID',
        },
    },
    'Location - Alchemy Laboratory, Bat Card Room (Bat Card)': {
        'Relic': {
            'stages.alchemyLaboratory.constants.breakableContainerDrops.batCard=': '=RELICID',
        },
    },
    'Location - Alchemy Laboratory, Skill of Wolf Room (Skill of Wolf)': {
        'Relic': {
            'stages.alchemyLaboratory.constants.breakableContainerDrops.skillOfWolf=': '=RELICID',
        },
    },
    'Location - Castle Entrance, After Drawbridge (Power of Wolf)': {
        'Relic': {
            'stages.castleEntrance.entities.horizontal.relicPowerOfWolf.entityTypeId=': 11,
            'stages.castleEntrance.entities.horizontal.relicPowerOfWolf.params=': '=RELICID',
            'stages.castleEntrance.entities.vertical.relicPowerOfWolf.entityTypeId=': 11,
            'stages.castleEntrance.entities.vertical.relicPowerOfWolf.params=': '=RELICID',
            'stages.castleEntranceRevisited.entities.horizontal.relicPowerOfWolf.entityTypeId=': 11,
            'stages.castleEntranceRevisited.entities.horizontal.relicPowerOfWolf.params=': '=RELICID',
            'stages.castleEntranceRevisited.entities.vertical.relicPowerOfWolf.entityTypeId=': 11,
            'stages.castleEntranceRevisited.entities.vertical.relicPowerOfWolf.params=': '=RELICID',
        },
        'Item': {
            'stages.castleEntrance.entities.horizontal.relicPowerOfWolf.entityTypeId=': 12,
            'stages.castleEntrance.entities.horizontal.relicPowerOfWolf.params=': 3,
            'stages.castleEntrance.entities.vertical.relicPowerOfWolf.entityTypeId=': 12,
            'stages.castleEntrance.entities.vertical.relicPowerOfWolf.params=': 3,
            'stages.castleEntrance.constants.uniqueItemDrops.dropUnusedItem=': '=ITEMID',
            'stages.castleEntranceRevisited.entities.horizontal.relicPowerOfWolf.entityTypeId=': 12,
            'stages.castleEntranceRevisited.entities.horizontal.relicPowerOfWolf.params=': 3,
            'stages.castleEntranceRevisited.entities.vertical.relicPowerOfWolf.entityTypeId=': 12,
            'stages.castleEntranceRevisited.entities.vertical.relicPowerOfWolf.params=': 3,
            'stages.castleEntranceRevisited.constants.uniqueItemDrops.dropUnusedItem=': '=ITEMID',
        },
    },
    'Location - Castle Entrance, Cube of Zoe Room (Cube of Zoe)': {
        'Relic': {
            'stages.castleEntrance.entities.horizontal.relicCubeOfZoe.entityTypeId=': 11,
            'stages.castleEntrance.entities.horizontal.relicCubeOfZoe.params=': '=RELICID',
            'stages.castleEntrance.entities.vertical.relicCubeOfZoe.entityTypeId=': 11,
            'stages.castleEntrance.entities.vertical.relicCubeOfZoe.params=': '=RELICID',
            'stages.castleEntranceRevisited.entities.horizontal.relicCubeOfZoe.entityTypeId=': 11,
            'stages.castleEntranceRevisited.entities.horizontal.relicCubeOfZoe.params=': '=RELICID',
            'stages.castleEntranceRevisited.entities.vertical.relicCubeOfZoe.entityTypeId=': 11,
            'stages.castleEntranceRevisited.entities.vertical.relicCubeOfZoe.params=': '=RELICID',
        },
    },
    'Location - Castle Keep, Ghost Card Room (Ghost Card)': {
        'Relic': {
            'stages.castleKeep.entities.horizontal.relicGhostCard.entityTypeId=': 11,
            'stages.castleKeep.entities.horizontal.relicGhostCard.params=': '=RELICID',
            'stages.castleKeep.entities.vertical.relicGhostCard.entityTypeId=': 11,
            'stages.castleKeep.entities.vertical.relicGhostCard.params=': '=RELICID',
        },
        'Item': {
            'stages.castleKeep.entities.horizontal.relicGhostCard.entityTypeId=': 12,
            'stages.castleKeep.entities.horizontal.relicGhostCard.params=': 19,
            'stages.castleKeep.entities.vertical.relicGhostCard.entityTypeId=': 12,
            'stages.castleKeep.entities.vertical.relicGhostCard.params=': 19,
            'stages.castleKeep.constants.uniqueItemDrops.dropUnusedItem2=': '=ITEMID',
        },
    },
    'Location - Castle Keep, Keep Area (Leap Stone)': {
        'Relic': {
            'stages.castleKeep.entities.horizontal.relicLeapStone.entityTypeId=': 11,
            'stages.castleKeep.entities.horizontal.relicLeapStone.params=': '=RELICID',
            'stages.castleKeep.entities.vertical.relicLeapStone.entityTypeId=': 11,
            'stages.castleKeep.entities.vertical.relicLeapStone.params=': '=RELICID',
        },
    },
    'Location - Castle Keep, Keep Area (Power of Mist)': {
        'Relic': {
            'stages.castleKeep.entities.horizontal.relicPowerOfMist.entityTypeId=': 11,
            'stages.castleKeep.entities.horizontal.relicPowerOfMist.params=': '=RELICID',
            'stages.castleKeep.entities.vertical.relicPowerOfMist.entityTypeId=': 11,
            'stages.castleKeep.entities.vertical.relicPowerOfMist.params=': '=RELICID',
        },
        'Item': {
            'stages.castleKeep.entities.horizontal.relicPowerOfMist.entityTypeId=': 12,
            'stages.castleKeep.entities.horizontal.relicPowerOfMist.params=': 17,
            'stages.castleKeep.entities.vertical.relicPowerOfMist.entityTypeId=': 12,
            'stages.castleKeep.entities.vertical.relicPowerOfMist.params=': 17,
            'stages.castleKeep.constants.uniqueItemDrops.dropUnusedItem1=': '=ITEMID',
        },
    },
    'Location - Catacombs, Spike Breaker Room (Spike Breaker)': {
        'Relic': {
            'stages.catacombs.entities.horizontal.itemSpikeBreaker.entityTypeId=': 11,
            'stages.catacombs.entities.horizontal.itemSpikeBreaker.params=': '=RELICID',
            'stages.catacombs.entities.vertical.itemSpikeBreaker.entityTypeId=': 11,
            'stages.catacombs.entities.vertical.itemSpikeBreaker.params=': '=RELICID',
        },
        'Item': {
            'stages.catacombs.entities.horizontal.itemSpikeBreaker.entityTypeId=': 12,
            'stages.catacombs.entities.horizontal.itemSpikeBreaker.params=': 16,
            'stages.catacombs.entities.vertical.itemSpikeBreaker.entityTypeId=': 12,
            'stages.catacombs.entities.vertical.itemSpikeBreaker.params=': 16,
            'stages.catacombs.constants.uniqueItemDrops.dropSpikeBreaker=': '=ITEMID',
        },
    },
    'Location - Clock Tower, Fire of Bat Room (Fire of Bat)': {
        'Relic': {
            'stages.clockTower.entities.horizontal.relicFireOfBat.entityTypeId=': 11,
            'stages.clockTower.entities.horizontal.relicFireOfBat.params=': '=RELICID',
            'stages.clockTower.entities.vertical.relicFireOfBat.entityTypeId=': 11,
            'stages.clockTower.entities.vertical.relicFireOfBat.params=': '=RELICID',
        },
        'Item': {
            'stages.clockTower.entities.horizontal.relicFireOfBat.entityTypeId=': 12,
            'stages.clockTower.entities.horizontal.relicFireOfBat.params=': 2,
            'stages.clockTower.entities.vertical.relicFireOfBat.entityTypeId=': 12,
            'stages.clockTower.entities.vertical.relicFireOfBat.params=': 2,
            'stages.clockTower.constants.uniqueItemDrops.dropSpikeBreaker=': '=ITEMID',
        },
    },
    'Location - Colosseum, Top of Elevator Shaft (Form of Mist)': {
        'Relic': {
            'stages.colosseum.entities.horizontal.relicFormOfMist.entityTypeId=': 11,
            'stages.colosseum.entities.horizontal.relicFormOfMist.params=': '=RELICID',
            'stages.colosseum.entities.vertical.relicFormOfMist.entityTypeId=': 11,
            'stages.colosseum.entities.vertical.relicFormOfMist.params=': '=RELICID',
        },
        'Item': {
            'stages.colosseum.entities.horizontal.relicFormOfMist.entityTypeId=': 12,
            'stages.colosseum.entities.horizontal.relicFormOfMist.params=': 2,
            'stages.colosseum.entities.vertical.relicFormOfMist.entityTypeId=': 12,
            'stages.colosseum.entities.vertical.relicFormOfMist.params=': 2,
            'stages.colosseum.constants.uniqueItemDrops.dropUnusedItem=': '=ITEMID',
        },
    },
    'Location - Long Library, Faerie Card Room (Faerie Card)': {
        'Relic': {
            'stages.longLibrary.entities.horizontal.relicFaerieCard.entityTypeId=': 11,
            'stages.longLibrary.entities.horizontal.relicFaerieCard.params=': '=RELICID',
            'stages.longLibrary.entities.vertical.relicFaerieCard.entityTypeId=': 11,
            'stages.longLibrary.entities.vertical.relicFaerieCard.params=': '=RELICID',
        },
        'Item': {
            'stages.longLibrary.entities.horizontal.relicFaerieCard.entityTypeId=': 12,
            'stages.longLibrary.entities.horizontal.relicFaerieCard.params=': 3,
            'stages.longLibrary.entities.vertical.relicFaerieCard.entityTypeId=': 12,
            'stages.longLibrary.entities.vertical.relicFaerieCard.params=': 3,
            'stages.longLibrary.constants.uniqueItemDrops.unusedItemDrop2=': '=ITEMID',
        },
    },
    'Location - Long Library, Lesser Demon Area (Soul of Bat)': {
        'Relic': {
            'stages.longLibrary.entities.horizontal.relicSoulOfBat.entityTypeId=': 11,
            'stages.longLibrary.entities.horizontal.relicSoulOfBat.params=': '=RELICID',
            'stages.longLibrary.entities.vertical.relicSoulOfBat.entityTypeId=': 11,
            'stages.longLibrary.entities.vertical.relicSoulOfBat.params=': '=RELICID',
        },
        'Item': {
            'stages.longLibrary.entities.horizontal.relicSoulOfBat.entityTypeId=': 12,
            'stages.longLibrary.entities.horizontal.relicSoulOfBat.params=': 0,
            'stages.longLibrary.entities.vertical.relicSoulOfBat.entityTypeId=': 12,
            'stages.longLibrary.entities.vertical.relicSoulOfBat.params=': 0,
            'stages.longLibrary.constants.uniqueItemDrops.unusedItemDrop1=': '=ITEMID',
        },
    },
    'Location - Long Library, Shop (Jewel of Open)': {
        'Relic': {
            'stages.longLibrary.constants.messages.shopItemName1.data=': '=RELICNAME',
            'stages.longLibrary.constants.shopRelics.jewelOfOpen=': '=RELICID',
            'stages.longLibrary.constants.shopMenuCheck.data=': '=RELICID_PLUS100',
        },
    },
    'Location - Long Library, Spellbook Area (Faerie Scroll)': {
        'Relic': {
            'stages.longLibrary.entities.horizontal.relicFaerieScroll.entityTypeId=': 11,
            'stages.longLibrary.entities.horizontal.relicFaerieScroll.params=': '=RELICID',
            'stages.longLibrary.entities.vertical.relicFaerieScroll.entityTypeId=': 11,
            'stages.longLibrary.entities.vertical.relicFaerieScroll.params=': '=RELICID',
        },
        'Item': {
            'stages.longLibrary.entities.horizontal.relicFaerieScroll.entityTypeId=': 12,
            'stages.longLibrary.entities.horizontal.relicFaerieScroll.params=': 11,
            'stages.longLibrary.entities.vertical.relicFaerieScroll.entityTypeId=': 12,
            'stages.longLibrary.entities.vertical.relicFaerieScroll.params=': 11,
            'stages.longLibrary.constants.uniqueItemDrops.unusedItemDrop3=': '=ITEMID',
        },
    },
    'Location - Marble Gallery, Gravity Boots Room (Gravity Boots)': {
        'Relic': {
            'stages.marbleGallery.entities.horizontal.relicGravityBoots.entityTypeId=': 11,
            'stages.marbleGallery.entities.horizontal.relicGravityBoots.params=': '=RELICID',
            'stages.marbleGallery.entities.vertical.relicGravityBoots.entityTypeId=': 11,
            'stages.marbleGallery.entities.vertical.relicGravityBoots.params=': '=RELICID',
        },
    },
    'Location - Marble Gallery, Spirit Orb Room (Spirit Orb)': {
        'Relic': {
            'stages.marbleGallery.entities.horizontal.relicSpiritOrb.entityTypeId=': 11,
            'stages.marbleGallery.entities.horizontal.relicSpiritOrb.params=': '=RELICID',
            'stages.marbleGallery.entities.vertical.relicSpiritOrb.entityTypeId=': 11,
            'stages.marbleGallery.entities.vertical.relicSpiritOrb.params=': '=RELICID',
        },
    },
    "Location - Olrox's Quarters, Echo of Bat Room (Echo of Bat)": {
        'Relic': {
            'stages.olroxsQuarters.entities.horizontal.relicEchoOfBat.entityTypeId=': 11,
            'stages.olroxsQuarters.entities.horizontal.relicEchoOfBat.params=': '=RELICID',
            'stages.olroxsQuarters.entities.vertical.relicEchoOfBat.entityTypeId=': 11,
            'stages.olroxsQuarters.entities.vertical.relicEchoOfBat.params=': '=RELICID',
        },
        'Item': {
            'stages.olroxsQuarters.entities.horizontal.relicEchoOfBat.entityTypeId=': 12,
            'stages.olroxsQuarters.entities.horizontal.relicEchoOfBat.params=': 0,
            'stages.olroxsQuarters.entities.vertical.relicEchoOfBat.entityTypeId=': 12,
            'stages.olroxsQuarters.entities.vertical.relicEchoOfBat.params=': 0,
            'stages.olroxsQuarters.constants.uniqueItemDrops.unusedItemDrop1=': '=ITEMID',
        },
    },
    "Location - Olrox's Quarters, Sword Card Room (Sword Card)": {
        'Relic': {
            'stages.olroxsQuarters.entities.horizontal.relicSwordCard.entityTypeId=': 11,
            'stages.olroxsQuarters.entities.horizontal.relicSwordCard.params=': '=RELICID',
            'stages.olroxsQuarters.entities.vertical.relicSwordCard.entityTypeId=': 11,
            'stages.olroxsQuarters.entities.vertical.relicSwordCard.params=': '=RELICID',
        },
        'Item': {
            'stages.olroxsQuarters.entities.horizontal.relicSwordCard.entityTypeId=': 12,
            'stages.olroxsQuarters.entities.horizontal.relicSwordCard.params=': 2,
            'stages.olroxsQuarters.entities.vertical.relicSwordCard.entityTypeId=': 12,
            'stages.olroxsQuarters.entities.vertical.relicSwordCard.params=': 2,
            'stages.olroxsQuarters.constants.uniqueItemDrops.unusedItemDrop2=': '=ITEMID',
        },
    },
    'Location - Outer Wall, Elevator Shaft Room (Soul of Wolf)': {
        'Relic': {
            'stages.outerWall.entities.horizontal.relicSoulOfWolf.entityTypeId=': 11,
            'stages.outerWall.entities.horizontal.relicSoulOfWolf.params=': '=RELICID',
            'stages.outerWall.entities.vertical.relicSoulOfWolf.entityTypeId=': 11,
            'stages.outerWall.entities.vertical.relicSoulOfWolf.params=': '=RELICID',
        },
        'Item': {
            'stages.outerWall.entities.horizontal.relicSoulOfWolf.entityTypeId=': 12,
            'stages.outerWall.entities.horizontal.relicSoulOfWolf.params=': 7,
            'stages.outerWall.entities.vertical.relicSoulOfWolf.entityTypeId=': 12,
            'stages.outerWall.entities.vertical.relicSoulOfWolf.params=': 7,
            'stages.outerWall.constants.uniqueItemDrops.unusedItemDrop=': '=ITEMID',
        },
    },
    'Location - Royal Chapel, Silver Ring Room (Silver Ring)': {
        'Relic': {
            'stages.royalChapel.entities.horizontal.itemSilverRing.entityTypeId=': 11,
            'stages.royalChapel.entities.horizontal.itemSilverRing.params=': '=RELICID',
            'stages.royalChapel.entities.vertical.itemSilverRing.entityTypeId=': 11,
            'stages.royalChapel.entities.vertical.itemSilverRing.params=': '=RELICID',
        },
        'Item': {
            'stages.royalChapel.entities.horizontal.itemSilverRing.entityTypeId=': 12,
            'stages.royalChapel.entities.horizontal.itemSilverRing.params=': 2,
            'stages.royalChapel.entities.vertical.itemSilverRing.entityTypeId=': 12,
            'stages.royalChapel.entities.vertical.itemSilverRing.params=': 2,
            'stages.royalChapel.constants.uniqueItemDrops.dropSilverRing=': '=ITEMID',
        },
    },
    'Location - Underground Caverns, False Save Room (Gold Ring)': {
        'Relic': {
            'stages.undergroundCaverns.functions.spawnGoldRing.0x0429FA78=': 11,
            'stages.undergroundCaverns.functions.spawnGoldRing.0x0429FA8C=': '=RELICID',
        },
        'Item': {
            'stages.bossScylla.constants.uniqueItemDrops.dropGoldRing=': '=ITEMID',
            'stages.undergroundCaverns.constants.uniqueItemDrops.dropGoldRing=': '=ITEMID',
        },
    },
    'Location - Underground Caverns, Holy Symbol Room (Holy Symbol)': {
        'Relic': {
            'stages.undergroundCaverns.entities.horizontal.relicHolySymbol.entityTypeId=': 11,
            'stages.undergroundCaverns.entities.horizontal.relicHolySymbol.params=': '=RELICID',
            'stages.undergroundCaverns.entities.vertical.relicHolySymbol.entityTypeId=': 11,
            'stages.undergroundCaverns.entities.vertical.relicHolySymbol.params=': '=RELICID',
        },
        'Item': {
            'stages.undergroundCaverns.entities.horizontal.relicHolySymbol.entityTypeId=': 12,
            'stages.undergroundCaverns.entities.horizontal.relicHolySymbol.params=': 3,
            'stages.undergroundCaverns.entities.vertical.relicHolySymbol.entityTypeId=': 12,
            'stages.undergroundCaverns.entities.vertical.relicHolySymbol.params=': 3,
            'stages.undergroundCaverns.constants.uniqueItemDrops.dropUnusedItem1=': '=ITEMID',
        },
    },
    'Location - Underground Caverns, Merman Statue Room (Merman Statue)': {
        'Relic': {
            'stages.undergroundCaverns.entities.horizontal.relicMermanStatue.entityTypeId=': 11,
            'stages.undergroundCaverns.entities.horizontal.relicMermanStatue.params=': '=RELICID',
            'stages.undergroundCaverns.entities.vertical.relicMermanStatue.entityTypeId=': 11,
            'stages.undergroundCaverns.entities.vertical.relicMermanStatue.params=': '=RELICID',
        },
        'Item': {
            'stages.undergroundCaverns.entities.horizontal.relicMermanStatue.entityTypeId=': 12,
            'stages.undergroundCaverns.entities.horizontal.relicMermanStatue.params=': 8,
            'stages.undergroundCaverns.entities.vertical.relicMermanStatue.entityTypeId=': 12,
            'stages.undergroundCaverns.entities.vertical.relicMermanStatue.params=': 8,
            'stages.undergroundCaverns.constants.uniqueItemDrops.dropUnusedItem2=': '=ITEMID',
        },
    },
}

starting_equipment = {
    'Special - Starting Equipment (Alucard Mail)': {
        'property': 'alucardMail',
        'writes': [
            ('0x000F50FC', -297),
            ('0x000F59CC', -297),
            ('0x041A92D8', -128),
        ],
    },
    'Special - Starting Equipment (Alucard Shield)': {
        'property': 'alucardShield',
        'writes': [
            ('0x000F5060', -128),
            ('0x000F59B4', -128),
            ('0x041A92D6', -128),
        ],
    },
    'Special - Starting Equipment (Alucard Sword)': {
        'property': 'alucardSword',
        'writes': [
            ('0x000F5000', -128),
            ('0x000F59A8', -128),
            ('0x041A92D4', -128),
        ],
    },
    'Special - Starting Equipment (Dragon Helm)': {
        'property': 'dragonHelm',
        'writes': [
            ('0x000F50C0', -297),
            ('0x000F59C0', -297),
            ('0x041A92DA', -128),
        ],
    },
    'Special - Starting Equipment (Necklace of J)': {
        'property': 'necklaceOfJ',
        'writes': [
            ('0x000F517C', -297),
            ('0x000F59E4', -297),
            ('0x041A92DE', -128),
        ],
    },
    'Special - Starting Equipment (Twilight Cloak)': {
        'property': 'twilightCloak',
        'writes': [
            ('0x000F5138', -297),
            ('0x000F59D8', -297),
            ('0x041A92DC', -128),
        ],
    },
}

starting_rewards = {
    'Special - Name Code Bonus Equipment (Axe Lord Armor)': ('axeLordArmor', -297),
    'Special - Name Code Bonus Equipment (Lapis Lazuli)': ('lapisLazuli', -297),
    'Special - Prologue Bonus Equipment (Heart Refresh)': ('heartRefresh', -128),
    'Special - Prologue Bonus Equipment (Neutron Bomb)': ('neutronBomb', -128),
    'Special - Prologue Bonus Equipment (Potion)': ('potion', -128),
}

if __name__ == '__main__':
    '''
    Usage
    python migrate_patch_from_python_to_js.py SOURCE TARGET
    '''
    parser = argparse.ArgumentParser()
    parser.add_argument('source', help='Input a filepath to the Python-generated patch file', type=str)
    parser.add_argument('target', help='Input a filepath for the output JSON', type=str)
    parser.add_argument('aliases', help='Input a filepath for the aliases JSON', type=str)
    args = parser.parse_args()
    with (
        open(os.path.normpath(args.source)) as source_file,
        open(os.path.normpath(args.aliases)) as aliases_file,
        open(os.path.normpath(args.target), 'w') as target_file,
    ):
        source = json.load(source_file)
        aliases = json.load(aliases_file)
        target = {
            'authors': [
                'Sestren',
            ],
            'description': [],
            'changes': [],
        }
        # Merge - File Select Messages
        merge = {}
        merge['messages'] = {
            'richterModeInstructions1.data=': source['Changes']['Constants']['Message - Richter Mode Instructions 1'],
            'richterModeInstructions2.data=': source['Changes']['Constants']['Message - Richter Mode Instructions 2'],
        }
        current_change = {
            'changeType': 'merge',
            'description': [
                'File Select Messages',
            ],
            'merge': merge,
        }
        target['changes'].append(current_change)
        # Merge - Rooms and Stages
        merge = {}
        merge['castleMap.data='] = source['Changes']['Castle Map']
        merge['castleMapReveals.data='] = {
            'left': source['Changes']['Castle Map Reveals'][0]['Left'],
            'top': source['Changes']['Castle Map Reveals'][0]['Top'],
            'bytesPerRow': source['Changes']['Castle Map Reveals'][0]['Bytes Per Row'],
            'rows': source['Changes']['Castle Map Reveals'][0]['Rows'],
            'grid': source['Changes']['Castle Map Reveals'][0]['Grid'],
        }
        merge['stages'] = {}
        for stage_property in stages.keys():
            if 'rooms' not in stages[stage_property]['scope']:
                continue
            stage_name = stages[stage_property]['name']
            merge['stages'][stage_property] = {
                'rooms': {},
            }
            for (room_property, room_name) in stages[stage_property]['rooms'].items():
                merge['stages'][stage_property]['rooms'][room_property] = {
                    'left=': source['Changes']['Stages'][stage_name]['Rooms'][stage_name + ', ' + room_name]['Left'],
                    'top=': source['Changes']['Stages'][stage_name]['Rooms'][stage_name + ', ' + room_name]['Top'],
                }
        merge['teleporters'] = {}
        for teleporter_name in source['Changes']['Teleporters'].keys():
            source_stage = teleporter_name.split(', ')[0].replace("'", '').replace(' ', '')
            target_stage = teleporter_name.split(', ')[1][len('Fake Room with Teleporter to '):].replace("'", '').replace(' ', '')
            teleporter_property = f'from{source_stage}To{target_stage}'
            stage_name = source['Changes']['Teleporters'][teleporter_name]['Stage']
            room_name = source['Changes']['Teleporters'][teleporter_name]['Room'].split(', ')[1]
            stage_property = None
            room_property = None
            for candidate_stage_property in stages.keys():
                if 'teleporters' not in stages[candidate_stage_property]['scope']:
                    continue
                if stages.get(candidate_stage_property, {}).get('name', None) == stage_name:
                    stage_property = candidate_stage_property
                    for (candidate_room_property, candidate_room_name) in stages[stage_property]['rooms'].items():
                        if candidate_room_name == room_name:
                            room_property = candidate_room_property
                            merge['teleporters'][teleporter_property] = {
                                'playerX=': source['Changes']['Teleporters'][teleporter_name]['Player X'],
                                'playerY=': source['Changes']['Teleporters'][teleporter_name]['Player Y'],
                                'roomOffset=': f'{stage_property}.{room_property}',
                                'targetStageId=': stage_property,
                            }
                            break
                    break
        current_change = {
            'changeType': 'merge',
            'description': [
                'Castle Map',
                'Castle Map Reveals',
                'Rooms',
            ],
            'merge': merge,
        }
        target['changes'].append(current_change)
        # Merge - Quest Rewards (Enemy Drops)
        merge = {
            'enemyDefinitions': {},
        }
        for (quest_name, reward_name) in source['Changes']['Quest Rewards'].items():
            if not quest_name.startswith('Enemy - '):
                continue
            (enemy_name, drop_name) = quest_name[len('Enemy - '):-1].split(' (')
            enemy_properties = set(enemy_groups.get(enemy_name, []))
            enemy_property = enemy_name.replace(',', '').replace("'", '')
            enemy_property = ''.join(enemy_property.split(' '))
            enemy_property = enemy_property[0].lower() + enemy_property[1:]
            enemy_properties.add(enemy_property)
            drop_property = 'rareItemId=' if drop_name == 'Rare Drop' else 'uncommonItemId='
            reward_property = reward_name.replace('-', '').replace("'", '').replace('(', '').replace(')', '').replace(' of ', ' Of ').replace(' and ', ' And ')
            reward_property = ''.join(reward_property.split(' '))
            reward_property = reward_property[0].lower() + reward_property[1:]
            for enemy_property in enemy_properties:
                if enemy_property not in merge['enemyDefinitions']:
                    merge['enemyDefinitions'][enemy_property] = {}
                merge['enemyDefinitions'][enemy_property][drop_property] = reward_property
        current_change = {
            'changeType': 'merge',
            'description': [
                'Enemy Drops',
            ],
            'merge': merge,
        }
        target['changes'].append(current_change)
        # Merge - Quest Rewards (Minor Locations)
        merge = {}
        for (quest_name, reward_name) in source['Changes']['Quest Rewards'].items():
            if not quest_name.startswith('Location - '):
                continue
            if quest_name in major_locations:
                continue
            if not reward_name.startswith('Item - '):
                print(reward_name, 'could not be placed at', quest_name)
                continue
            (stage_property, location_property) = (None, None)
            if quest_name in unique_item_drops:
                (stage_property, location_property) = unique_item_drops[quest_name]
            else:
                (stage_name, location_name) = quest_name[len('Location - '):-1].split(' (')
                stage_property = stage_name.replace('-', '').replace("'", '').split(', ')[0]
                stage_property = ''.join(stage_property.split(' '))
                stage_property = stage_property[0].lower() + stage_property[1:]
                location_property = location_name.replace('-', '').replace("'", '').split(', ')[0]
                location_property = 'drop' + ''.join(location_property.split(' '))
            reward_property = reward_name.replace('-', '').replace("'", '').replace('(', '').replace(')', '').replace(' of ', ' Of ').replace(' and ', ' And ')
            reward_property = ''.join(reward_property.split(' '))
            reward_property = reward_property[0].lower() + reward_property[1:]
            stage_properties = [
                stage_property,
            ]
            if stage_property == 'castleEntrance':
                stage_properties.append('castleEntranceRevisited')
            for stage_property in stage_properties:
                if 'stages' not in merge:
                    merge['stages'] = {}
                if stage_property not in merge['stages']:
                    merge['stages'][stage_property] = {}
                if 'constants' not in merge['stages'][stage_property]:
                    merge['stages'][stage_property]['constants'] = {}
                if 'uniqueItemDrops' not in merge['stages'][stage_property]['constants']:
                    merge['stages'][stage_property]['constants']['uniqueItemDrops'] = {}
                if location_property + '=' in merge['stages'][stage_property]['constants']['uniqueItemDrops']:
                    print(location_property, 'already exists in', stage_name)
                merge['stages'][stage_property]['constants']['uniqueItemDrops'][location_property + '='] = reward_property
        current_change = {
            'changeType': 'merge',
            'description': [
                'Unique Item Drops',
            ],
            'merge': merge,
        }
        target['changes'].append(current_change)
        # Merge - Quest Rewards (Major Locations)
        merge = {}
        for (quest_name, reward_name) in source['Changes']['Quest Rewards'].items():
            if quest_name not in major_locations:
                continue
            reward_type = reward_name.split(' - ')[0]
            if reward_type not in major_locations[quest_name]:
                print(reward_name, 'could not be placed at', quest_name)
                continue
            # if quest_name == 'Location - Long Library, Shop (Jewel of Open)':
                # Jewel of Open needs to be handled differently from most other relics
                # continue
            reward_property = reward_name.replace('-', '').replace("'", '').replace('(', '').replace(')', '').replace(' of ', ' Of ').replace(' and ', ' And ')
            reward_property = ''.join(reward_property.split(' '))
            reward_property = reward_property[0].lower() + reward_property[1:]
            for (property_key, lookup_key) in major_locations[quest_name][reward_type].items():
                property_value = lookup_key
                if isinstance(lookup_key, str):
                    if lookup_key.startswith('=RELICID'):
                        property_value = aliases.get('_values', {}).get('relicIds', {}).get(reward_property, reward_property)
                    elif lookup_key.startswith('=RELICNAME'):
                        property_value = reward_name.split(' - ')[1]
                    elif lookup_key.startswith('=ITEMID'):
                        property_value = aliases.get('_values', {}).get('itemIds', {}).get(reward_property, reward_property)
                    if lookup_key.endswith('_PLUS100'):
                        property_value += 100
                merge[property_key] = property_value
        current_change = {
            'changeType': 'merge',
            'description': [
                'Relic Orbs',
            ],
            'merge': merge,
        }
        target['changes'].append(current_change)
        # Bone Scimitar drops
        merge = {}
        for (quest_name, reward_name) in source['Changes']['Quest Rewards'].items():
            if not quest_name.startswith('Special - Guaranteed Drop'):
                continue
            if not reward_name.startswith('Item - '):
                continue
            bone_scimitar_color = quest_name[:-1].split(' (')[1].split(', ')[1]
            bone_scimitar_color = bone_scimitar_color[0].lower() + bone_scimitar_color[1:]
            reward_property = reward_name.replace('-', '').replace("'", '').replace('(', '').replace(')', '').replace(' of ', ' Of ').replace(' and ', ' And ')
            reward_property = ''.join(reward_property.split(' '))
            reward_property = reward_property[0].lower() + reward_property[1:]
            print(reward_property, aliases.get('_values', {}).get('itemDropIds', {}).get(reward_property, 0x80))
            shifted_item_id = aliases.get('_values', {}).get('itemDropIds', {}).get(reward_property, 0x80) - 0x80
            if 'stages' not in merge:
                merge['stages'] = {}
            if 'castleEntrance' not in merge['stages']:
                merge['stages']['castleEntrance'] = {}
            if 'constants' not in merge['stages']['castleEntrance']:
                merge['stages']['castleEntrance']['constants'] = {}
            if 'boneScimitarDrops' not in merge['stages']['castleEntrance']['constants']:
                merge['stages']['castleEntrance']['constants']['boneScimitarDrops'] = {}
            merge['stages']['castleEntrance']['constants']['boneScimitarDrops'][bone_scimitar_color + '.data='] = shifted_item_id
        current_change = {
            'changeType': 'merge',
            'description': [
                'Bone Scimitar drops',
            ],
            'merge': merge,
        }
        target['changes'].append(current_change)
        # Starting equipment
        merge = {}
        for (quest_name, reward_name) in source['Changes']['Quest Rewards'].items():
            if quest_name not in starting_equipment:
                continue
            write_info = starting_equipment[quest_name]
            equipment_property = write_info['property']
            reward_property = reward_name.replace('-', '').replace("'", '').replace('(', '').replace(')', '').replace(' of ', ' Of ').replace(' and ', ' And ')
            reward_property = ''.join(reward_property.split(' '))
            reward_property = reward_property[0].lower() + reward_property[1:]
            for (write_property, value_offset) in write_info.get('writes', []):
                shifted_item_id = aliases.get('_values', {}).get('itemDropIds', {}).get(reward_property, value_offset) + value_offset
                if 'startingEquipment' not in merge:
                    merge['startingEquipment'] = {}
                if equipment_property not in merge['startingEquipment']:
                    merge['startingEquipment'][equipment_property] = {}
                merge['startingEquipment'][equipment_property][write_property + '.data='] = shifted_item_id
        current_change = {
            'changeType': 'merge',
            'description': [
                'Starting equipment',
            ],
            'merge': merge,
        }
        target['changes'].append(current_change)
        # Starting rewards
        merge = {}
        for (quest_name, reward_name) in source['Changes']['Quest Rewards'].items():
            if quest_name not in starting_rewards:
                continue
            (equipment_property, value_offset) = starting_rewards[quest_name]
            reward_property = reward_name.replace('-', '').replace("'", '').replace('(', '').replace(')', '').replace(' of ', ' Of ').replace(' and ', ' And ')
            reward_property = ''.join(reward_property.split(' '))
            reward_property = reward_property[0].lower() + reward_property[1:]
            shifted_item_id = aliases.get('_values', {}).get('itemDropIds', {}).get(reward_property, value_offset) + value_offset
            if 'startingRewards' not in merge:
                merge['startingRewards'] = {}
            merge['startingRewards'][equipment_property + '.data='] = shifted_item_id
        current_change = {
            'changeType': 'merge',
            'description': [
                'Starting rewards',
            ],
            'merge': merge,
        }
        target['changes'].append(current_change)
        # Write out target file
        json.dump(target, target_file, indent='    ', sort_keys=True)