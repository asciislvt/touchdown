from typing import Callable
from touchdown.components.component import Component
from touchdown.components.label_component import LabelComponent
from touchdown.entities.entity import Entity


class InteractableComponent(Component):
    def __init__(
        self,
        entity: Entity,
        on_interact: Callable[..., None] | None = None,
    ) -> None:
        super().__init__(entity)
        self.on_interact: Callable[..., None] = (
            on_interact if on_interact else lambda e: None
        )

    def interact(self) -> None:
        self.on_interact(self.entity)
