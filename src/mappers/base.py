from typing import TypeVar

from pydantic import BaseModel

SchemaType = TypeVar("SchemaType", bound=BaseModel)


class DataMapper:
    schema: type[SchemaType] #type:ignore

    @classmethod
    def to_domain_entity(cls, model):
        return cls.schema.model_validate(model, from_attributes=True) #type:ignore
