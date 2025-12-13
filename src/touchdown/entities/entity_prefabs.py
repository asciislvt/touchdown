from typing import Callable

import pykraken as kn

from touchdown.components.collision_component import CollisionComponent
from touchdown.components.key_input_component import KeyInputComponent
from touchdown.components.movement_component import MovementComponent
from touchdown.components.sprite_component import SpriteComponent
from touchdown.entities.entity import Entity
from touchdown.globals import Globals


class EntityPrefabs:
    @staticmethod
    def create_entity_from_data(entity_data: dict) -> Entity:
        entity_type = entity_data["id"]
        pos_x = entity_data["x"] * 2
        pos_y = entity_data["y"] * 2
        entity_position = kn.Vec2(pos_x, pos_y)
        custom_fields = entity_data["customFields"]

        print(f"Creating entity of type: {entity_type}")
        if entity_type not in EntityPrefabs.entity_types:
            print(f"Warning: Entity type '{entity_type}' not found in prefabs.")
            return Entity()
        entity = EntityPrefabs.entity_types[entity_type](entity_position, custom_fields)

        return entity

    @staticmethod
    def create_player(position: kn.Vec2, custom_params: dict = {}) -> Entity:
        accel: float = custom_params.get("accel", 80.0)
        decel: float = custom_params.get("decel", 20.0)
        max_speed: float = custom_params.get("max_speed", 40.0)
        player: Entity = Entity(position)

        player.add_component(KeyInputComponent(player))
        player.add_component(SpriteComponent(player, "assets/sprites/player.png"))
        player.add_component(MovementComponent(player, accel, decel, max_speed))
        player.add_component(
            CollisionComponent(
                player,
                kn.Rect(position, 14, 14),
                "dynamic",
            )
        )
        if Globals._instance is None:
            raise Exception("Globals singleton instance is not initialized.")

        Globals._instance.set_player_entity(player)

        # print("Player entity created at position: %r" % position)
        return player

    @staticmethod
    def create_static_object(
        position: kn.Vec2, width: int = 16, height: int = 16
    ) -> Entity:
        static_object: Entity = Entity(position)

        static_object.add_component(SpriteComponent(static_object, None, width, height))
        static_object.add_component(
            CollisionComponent(
                static_object, kn.Rect(static_object.position, width, height), "static"
            )
        )

        # print("Static object entity created at position: %r" % position)
        return static_object

    @staticmethod
    def create_collision_block(position: kn.Vec2, collision_rect: kn.Rect) -> Entity:
        pos: kn.Vec2 = kn.Vec2(collision_rect.x, collision_rect.y)
        collision_block: Entity = Entity(pos)

        collision_block.add_component(
            CollisionComponent(
                collision_block,
                collision_rect,
                "static",
            )
        )

        # print("Collision block entity created at position: %r" % position)
        return collision_block

    # NOTE: Add new entity types here, lol
    entity_types: dict[str, Callable] = {
        "Player": create_player,
    }
