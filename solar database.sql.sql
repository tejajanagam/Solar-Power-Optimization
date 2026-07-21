CREATE DATABASE solarDB;
USE solarDB;

SHOW GLOBAL VARIABLES LIKE 'local_infile';

CREATE TABLE wms1(
    DATE_TIME DATETIME,
    GII INT,
    MODULE_TEMP FLOAT,
    RAIN FLOAT,
    AMBIENT_TEMPRETURE FLOAT,
    year INT,
    month INT,
    day INT,
    weekday VARCHAR(20),
    hour INT,
    is_rainy VARCHAR(10),
    rain_category VARCHAR(20)
);

LOAD DATA LOCAL INFILE 'C:/Users/tejaj/Downloads/Dataset_253 (1)/Dataset_253/0001Final WMS Report_updated and preprocessed.csv'
INTO TABLE wms1
FIELDS TERMINATED BY ','
ENCLOSED BY '"'         
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

select *from wms1;




create table inverter(DATE_TIME datetime,
UNIT1_INV1   float,
UNIT1_INV2    float,
UNIT2_INV1    float,
UNIT2_INV2    float
);

LOAD DATA LOCAL INFILE "C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/02Inverter dataset final02.csv"
INTO TABLE inverter
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"' 
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

select *from inverter;


SET SQL_SAFE_UPDATES = 0;

DELETE FROM inverter
WHERE DATE_TIME LIKE '0000-00-00%';

SET SQL_SAFE_UPDATES = 1;

SELECT DATE_TIME, GII, RAIN, MODULE_TEMP, AMBIENT_TEMPRETURE 
FROM wms1
LIMIT 100;

