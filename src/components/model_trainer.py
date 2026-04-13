import os
import sys
from dataclasses import dataclass

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

from src.exception import CustomException
from src.logger import logger
from src.utils import save_object


# ==============================
# Config Class
# ==============================
@dataclass
class ModelTrainerConfig:
    trained_model_file_path: str = os.path.join("artifacts", "model.pkl")


# ==============================
# Model Trainer Class
# ==============================
class ModelTrainer:
    def __init__(self):
        self.model_trainer_config = ModelTrainerConfig()

    def initiate_model_trainer(self, train_array, test_array):
        try:
            logger.info("Splitting training and test input data")

            X_train, y_train = train_array[:, :-1], train_array[:, -1]
            X_test, y_test = test_array[:, :-1], test_array[:, -1]

            model = LinearRegression()

            logger.info("Training model started")
            model.fit(X_train, y_train)

            logger.info("Model training completed")

            y_pred = model.predict(X_test)

            r2_square = r2_score(y_test, y_pred)
            logger.info(f"Model R2 Score: {r2_square}")

            # Save model
            save_object(
                file_path=self.model_trainer_config.trained_model_file_path,
                obj=model
            )

            return r2_square

        except Exception as e:
            raise CustomException(e, sys)