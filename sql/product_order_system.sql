# CREATE TABLE  IF NOT EXISTS  Category(
#     id INT PRIMARY KEY AUTO_INCREMENT,
#     name VARCHAR(100) UNIQUE ,
#     description TEXT null ,
#     is_active BOOLEAN DEFAULT TRUE
# );
#
# CREATE TABLE IF NOT EXISTS Product(
#     id INT PRIMARY KEY AUTO_INCREMENT,
#     category_id INT NOT NULL ,
#     FOREIGN KEY (category_id) REFERENCES Category(id) ON DELETE CASCADE,
#     name VARCHAR(255),
#     sku VARCHAR(20) UNIQUE,
#     description TEXT,
#     price DECIMAL(10,2)  NOT NULL CHECK (price >= 0),
#     image VARCHAR(100) NULL ,
#     available_quantity INT UNSIGNED NOT NULL DEFAULT (0),
#     tags JSON,
#     created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
#     updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
#                     );
#
# CREATE TABLE  IF NOT EXISTS User (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     password VARCHAR(128) NOT NULL,
#     last_login DATETIME DEFAULT NULL,
#     is_superuser BOOLEAN NOT NULL,
#     username VARCHAR(150) NOT NULL UNIQUE,
#     first_name VARCHAR(150) NOT NULL,
#     last_name VARCHAR(150) NOT NULL,
#     email VARCHAR(254) NOT NULL,
#     is_staff BOOLEAN NOT NULL,
#     is_active BOOLEAN NOT NULL,
#     date_joined DATETIME NOT NULL
# );
#
#
# CREATE TABLE IF NOT EXISTS  Address(
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     user INT NOT NULL ,
#     FOREIGN KEY (user) REFERENCES User(id) ON DELETE CASCADE,
#     address_line1 VARCHAR(255),
#     address_line2 VARCHAR(255) NULL,
#     city VARCHAR(100),
#     state VARCHAR(100),
#     postal_code VARCHAR(10),
#     country VARCHAR(100),
#     is_default BOOLEAN DEFAULT FALSE
# );
#
# CREATE TABLE IF NOT EXISTS  `Order`(
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     user INT NOT NULL ,
#     FOREIGN KEY (user) REFERENCES User(id) ON DELETE CASCADE ,
#     order_number VARCHAR(20) UNIQUE ,
#     address INT NOT NULL ,
#     FOREIGN KEY (address) REFERENCES Address(id) ON DELETE CASCADE ,
#     status VARCHAR(20) CHECK ( status IN ('pending', 'processing', 'shipped', 'delivered', 'cancelled') ) DEFAULT ('pending'),
#     total_price DECIMAL(10, 2) DEFAULT (0),
#     placed_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL
# );
#
# CREATE TABLE  IF NOT EXISTS  OrderItem(
#     id INT AUTO_INCREMENT PRIMARY KEY ,
#     `order` INT NOT NULL ,
#     FOREIGN KEY (`order`) REFERENCES `Order`(id),
#     product INT NOT NULL ,
#     FOREIGN KEY (product) REFERENCES Product(id),
#     quantity INT UNSIGNED DEFAULT 1,
#     price_at_order DECIMAL(10, 2)
# );
#
# CREATE TABLE  IF NOT EXISTS  Review(
#     id INT AUTO_INCREMENT PRIMARY KEY ,
#     user INT NOT NULL ,
#     FOREIGN KEY (user) REFERENCES User(id),
#     product INT NOT NULL ,
#     FOREIGN KEY (product) REFERENCES Product(id),
#     rating INT,
#     comment TEXT,
#     created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
#     UNIQUE KEY unique_together (user, product)
# );