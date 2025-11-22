from __future__ import annotations
from typing import List, Dict
import random

class Relationship(object):
    def __init__(self, fst: Entity, snd: Entity, bond: float):
        self.fst = fst
        self.snd = snd
        self.bond = bond
    
    def __str__(self):
        return f"Relationship of ({self.fst}) and ({self.snd}) = {self.bond}"
    def __repr__(self):
        return str(self)

class Entity(object):
    relationship: Dict[Entity, float]

    def __init__(self, name: str, id: int):
        self.name = name
        self.id   = id
        self.relationship = {}

    def __str__(self):
        return f"{self.name} #{self.id}"
    def __repr__(self):
        return str(self)
    def add_relationship(self, other: Entity, bond: float):
        self.relationship[other] = bond

FST_NAMES = [ "Wallace", "Marcus", "Julian", "Edgar", "Leon", "Victor", "Harlan", "Silas", "Arthur", "Cedric", ]
SND_NAMES = [ "Graves", "Hawthorne", "Blackwell", "Ridgeway", "Voss", "Winters", "Mercer", "Crowford", "Kensington", "Ashford", ]

def generate_random_name():
    fst_name = FST_NAMES[random.randrange(0, len(FST_NAMES))]
    snd_name = SND_NAMES[random.randrange(0, len(SND_NAMES))]
    return f"{fst_name} {snd_name}"

class Environment(object):
    entities: List[Entity]
    relationships: List[Relationship]

    def __init__(self):
        self.entities = []
        self.relationships = []

    def dump_population(self):
        print("Population:")
        for entity in self.entities:
            print(entity)
        print("Relationship:")
        for relationship in self.relationships:
            print(relationship)
    
    def connect(self, a: Entity, b: Entity, bond: float):
        self.relationships.append(Relationship(a, b, bond))
        a.add_relationship(b, bond)
        b.add_relationship(a, bond)

    def get_random_entity(self, exceptions: List[int] | None = None) -> Entity:
        index = random.randrange(0, len(self.entities))
        if exceptions is not None:
            while index in exceptions:
                index = random.randrange(0, len(self.entities))
        entity = self.entities[index]
        return entity

    def generate_randomized_configuration(self, n_entities: int = 10):
        for _ in range(n_entities):
            self.generate_randomized_entity()

        for i in range(n_entities):
            for j in range(i + 1, n_entities):
                i_ent = self.entities[i]
                j_ent = self.entities[j]
                bond = random.random()
                # A bit of constraint so we don't generate a lot of relationship
                if bond < 0.5:
                    continue
                bond = (bond - 0.5)/0.5
                self.connect(i_ent, j_ent, bond)

    def generate_randomized_entity(self) -> Entity:
        id = len(self.entities)
        self.entities.append(Entity(id=id, name=generate_random_name()))
        return self.entities[id]

    def get_connection_route_via_other_impl(self, 
                                            stack: List[Entity], 
                                            routes: List[List[Entity]], 
                                            dst: Entity):
        curr = stack[-1]
        for next_ent in curr.relationship.keys():
            if next_ent in stack:
                continue
            stack.append(next_ent)
            if next_ent.id == dst.id:
                routes.append(stack.copy())
            else:
                self.get_connection_route_via_other_impl(stack, routes, dst)
            stack.pop()

    def get_connection_route_via_other(self, src: Entity, dst: Entity) -> List[List[Entity]]:
        stack = [src]
        routes = []
        self.get_connection_route_via_other_impl(stack, routes, dst)
        return routes

    def connect_via_other(self, src: Entity, dst: Entity):
        print(f"Trying to connect {src} to {dst} via others")
        routes = self.get_connection_route_via_other(src, dst)
        if len(routes) < 1:
            print("  > Could not connect")
            return
        print("  > Available routes:")
        for i, route in enumerate(routes):
            print(f"    > Route #{i} with length of {len(route)}")

env = Environment()
env.generate_randomized_configuration()
mid = env.get_random_entity()
dst = env.generate_randomized_entity()
src = env.get_random_entity([mid.id])
env.connect(dst, mid, 0.7)
env.dump_population()
env.connect_via_other(src, dst)

