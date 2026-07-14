from sqlalchemy import INTEGER , String, FLOAT, ForeignKey
from sqlalchemy.orm import Mapped , mapped_column, relationship
from sqlalchemy import Table

from db import Base

package_truck = Table(
    "package_truck",
    Base.metadata,
    mapped_column("package_id", INTEGER, ForeignKey("packages.id"), primary_key=True),
    mapped_column("truck_id", INTEGER, ForeignKey("trucks.id"), primary_key=True)
)

class Warehouse(Base):
    __tablename__ = "warehouses"
    id: Mapped[int] = mapped_column(INTEGER, primary_key=True)
    warehouse_name: Mapped[str] = mapped_column(String(255), nullable=False)
    location: Mapped[str] = mapped_column(String(255), nullable=False)

    packages = relationship("Package", back_populates="warehouse")

class Package(Base):
    __tablename__ = "packages"
    id: Mapped[int] = mapped_column(INTEGER, primary_key=True)
    package_code: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    weight: Mapped[float] = mapped_column(FLOAT, nullable=False)

    warehouse_id: Mapped[int] = mapped_column(INTEGER, ForeignKey('warehouses.id'))

    warehouse = relationship("Warehouse", back_populates="packages")
    waybill = relationship("Waybill",back_populates="package", uselist=False, cascade="")
    trucks = relationship("Truck", secondary=package_truck, back_populates="packages")

class Waybill(Base):
    __tablename__ = "waybills"
    id: Mapped[int] = mapped_column(INTEGER, primary_key=True)
    tracking_number: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    shipping_status: Mapped[str] = mapped_column(String(255), nullable=False)

    package_id: Mapped[int] = mapped_column(INTEGER, ForeignKey('packages.id'), unique=True) 

    package = relationship("Package" , back_populates="waybill", uselist=False, cascade="all, delete")

class Truck(Base):
    __tablename__ = "trucks"
    id: Mapped[int] = mapped_column(INTEGER, primary_key=True)
    license_plate: Mapped[str] = mapped_column(String(255), nullable=False)

    packages = relationship("Package",secondary=package_truck,back_populates="trucks")



