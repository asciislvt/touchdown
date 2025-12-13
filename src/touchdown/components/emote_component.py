import pykraken as kn
from touchdown.components.component import Component
from touchdown.components.sprite_component import SpriteComponent
from touchdown.entities.entity import Entity


class EmoteComponenet(Component):
    def __init__(self, entity: Entity, sprite_component: SpriteComponent):
        super().__init__(entity)
        self.sprite_component = sprite_component
        self.current_emote: str | None = None
