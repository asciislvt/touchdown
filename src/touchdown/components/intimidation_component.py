from touchdown.components.component import Component
from touchdown.entities.entity import Entity


class IntimidationComponent(Component):
    def __init__(self, entity: Entity):
        super().__init__(entity)
