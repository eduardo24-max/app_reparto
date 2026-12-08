from sqlalchemy.orm import Session

from . import models, schemas


class ProductoConInventarioError(Exception):
    """Se lanza al intentar eliminar un producto que todavia tiene registros en inventario."""
    pass


class InventarioConPlatilloError(Exception):
    """Se lanza al intentar eliminar un registro de inventario cuyo producto todavia tiene platillos."""
    pass


class ProductoConPlatilloError(Exception):
    """Se lanza al intentar eliminar un producto que todavia tiene platillos asociados."""
    pass


class TrabajadorConPlatilloError(Exception):
    """Se lanza al intentar eliminar un trabajador que todavia tiene platillos asignados."""
    pass


# ---------- Producto ----------
def get_productos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Producto).offset(skip).limit(limit).all()


def get_producto(db: Session, id_prod: int):
    return db.query(models.Producto).filter(models.Producto.id_prod == id_prod).first()


def create_producto(db: Session, producto: schemas.ProductoCreate):
    db_obj = models.Producto(**producto.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def update_producto(db: Session, id_prod: int, cambios: schemas.ProductoCreate):
    db_obj = get_producto(db, id_prod)
    if not db_obj:
        return None
    for campo, valor in cambios.model_dump().items():
        setattr(db_obj, campo, valor)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def delete_producto(db: Session, id_prod: int):
    db_obj = get_producto(db, id_prod)
    if not db_obj:
        return None

    tiene_platillo = (
        db.query(models.Platillo)
        .filter(models.Platillo.id_prod == id_prod)
        .first()
    )
    if tiene_platillo:
        raise ProductoConPlatilloError(
            f"No se puede eliminar el producto {id_prod}: tiene platillos asociados. Elimina o reasigna esos platillos primero."
        )

    tiene_inventario = (
        db.query(models.Inventario)
        .filter(models.Inventario.id_prod == id_prod)
        .first()
    )
    if tiene_inventario:
        raise ProductoConInventarioError(
            f"No se puede eliminar el producto {id_prod}: tiene registros en inventario. Elimina o reasigna el inventario primero."
        )

    db.delete(db_obj)
    db.commit()
    return db_obj


# ---------- Trabajador ----------
def get_trabajadores(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Trabajador).offset(skip).limit(limit).all()


def get_trabajador(db: Session, id: int):
    return db.query(models.Trabajador).filter(models.Trabajador.id == id).first()


def create_trabajador(db: Session, trabajador: schemas.TrabajadorCreate):
    db_obj = models.Trabajador(**trabajador.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def update_trabajador(db: Session, id: int, cambios: schemas.TrabajadorCreate):
    db_obj = get_trabajador(db, id)
    if not db_obj:
        return None
    for campo, valor in cambios.model_dump().items():
        setattr(db_obj, campo, valor)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def delete_trabajador(db: Session, id: int):
    db_obj = get_trabajador(db, id)
    if not db_obj:
        return None

    tiene_platillo = (
        db.query(models.Platillo)
        .filter(models.Platillo.id_trabajador == id)
        .first()
    )
    if tiene_platillo:
        raise TrabajadorConPlatilloError(
            f"No se puede eliminar el trabajador {id}: tiene platillos asignados. Reasigna esos platillos primero."
        )

    db.delete(db_obj)
    db.commit()
    return db_obj


# ---------- Platillo ----------
def get_platillos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Platillo).offset(skip).limit(limit).all()


def get_platillo(db: Session, id_plat: int):
    return db.query(models.Platillo).filter(models.Platillo.id_plat == id_plat).first()


def create_platillo(db: Session, platillo: schemas.PlatilloCreate):
    db_obj = models.Platillo(**platillo.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def update_platillo(db: Session, id_plat: int, cambios: schemas.PlatilloCreate):
    db_obj = get_platillo(db, id_plat)
    if not db_obj:
        return None
    for campo, valor in cambios.model_dump().items():
        setattr(db_obj, campo, valor)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def delete_platillo(db: Session, id_plat: int):
    db_obj = get_platillo(db, id_plat)
    if not db_obj:
        return None
    db.delete(db_obj)
    db.commit()
    return db_obj


# ---------- Inventario ----------
def get_inventarios(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Inventario).offset(skip).limit(limit).all()


def get_inventario(db: Session, id: int):
    return db.query(models.Inventario).filter(models.Inventario.id == id).first()


def create_inventario(db: Session, inventario: schemas.InventarioCreate):
    db_obj = models.Inventario(**inventario.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def update_inventario(db: Session, id: int, cambios: schemas.InventarioCreate):
    db_obj = get_inventario(db, id)
    if not db_obj:
        return None
    for campo, valor in cambios.model_dump().items():
        setattr(db_obj, campo, valor)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def delete_inventario(db: Session, id: int):
    db_obj = get_inventario(db, id)
    if not db_obj:
        return None

    tiene_platillo = (
        db.query(models.Platillo)
        .filter(models.Platillo.id_prod == db_obj.id_prod)
        .first()
    )
    if tiene_platillo:
        raise InventarioConPlatilloError(
            f"No se puede eliminar el inventario del producto {db_obj.id_prod}: tiene platillos asociados. Elimina o reasigna esos platillos primero."
        )

    db.delete(db_obj)
    db.commit()
    return db_obj
