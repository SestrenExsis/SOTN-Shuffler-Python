# External libraries
import hashlib
import json
import os

# Local libraries
import mapper
import normalizer

if __name__ == '__main__':
    '''
    Usage
    python debugger.py
    '''
    stage_name = 'Abandoned Mine'
    hash_of_rooms = '2aaa899e74a53868bfa138d880d87101831a82176858c0e0faa8acce522d2581'
    # 2aaa899e74a53868bfa138d880d87101831a82176858c0e0faa8acce522d2581
    with open(os.path.join('build', 'shuffler', stage_name, hash_of_rooms + '.json')) as mapper_data_json:
        mapper_data = json.load(mapper_data_json)
        mapper_data_json.close()
    mapper_core = mapper.MapperData().get_core()
    stage_mapper = mapper.Mapper(mapper_core, stage_name, mapper_data['Seed'])
    stage_mapper.generate(mapper.stages[stage_name], mapper_data.get('Settings', {}).get('Require matching node types', False))
    stage_mapper.stage.normalize_bounds()
    stage_mapper.debug = True
    print('Validate before normalization')
    print(stage_mapper.validate_connections(False))
    print(stage_mapper.validate_connections(True))
    print('Normalize room connections')
    for room_name in normalizer.stages.get(stage_name, {}):
        for node_name in stage_mapper.stage.rooms[room_name].nodes.keys():
            if (room_name, node_name) in normalizer.nodes:
                print('', (room_name, node_name))
                stage_mapper.stage.rooms[room_name].nodes[node_name].type = normalizer.nodes[(room_name, node_name)]
    print('Validate after normalization')
    print(stage_mapper.validate_connections(False))
    print(stage_mapper.validate_connections(True))
    stage_changes = stage_mapper.stage.get_changes()
    hash_of_rooms = hashlib.sha256(json.dumps(stage_changes['Rooms'], sort_keys=True).encode()).hexdigest()
