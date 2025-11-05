from database import engine, Base
import models  # import your models to register tables

Base.metadata.create_all(bind=engine)
