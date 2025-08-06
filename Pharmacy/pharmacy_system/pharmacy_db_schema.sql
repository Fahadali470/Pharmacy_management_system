-- Create database if not exists

USE pharmacy_db;
-- Django's built-in tables
CREATE TABLE django_migrations (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    app VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    applied DATETIME NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE django_content_type (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    app_label VARCHAR(100) NOT NULL,
    model VARCHAR(100) NOT NULL,
    UNIQUE (app_label, model)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE auth_permission (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    content_type_id INT NOT NULL,
    codename VARCHAR(100) NOT NULL,
    FOREIGN KEY (content_type_id) REFERENCES django_content_type (id),
    UNIQUE (content_type_id, codename)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE auth_group (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    name VARCHAR(150) NOT NULL UNIQUE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE auth_group_permissions (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    group_id INT NOT NULL,
    permission_id INT NOT NULL,
    FOREIGN KEY (group_id) REFERENCES auth_group (id) ON DELETE CASCADE,
    FOREIGN KEY (permission_id) REFERENCES auth_permission (id) ON DELETE CASCADE,
    UNIQUE (group_id, permission_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE django_session (
    session_key VARCHAR(40) NOT NULL PRIMARY KEY,
    session_data LONGTEXT NOT NULL,
    expire_date DATETIME NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE django_admin_log (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    action_time DATETIME NOT NULL,
    object_id LONGTEXT NULL,
    object_repr VARCHAR(200) NOT NULL,
    action_flag SMALLINT UNSIGNED NOT NULL,
    change_message LONGTEXT NOT NULL,
    content_type_id INT NULL,
    user_id INT NOT NULL,
    FOREIGN KEY (content_type_id) REFERENCES django_content_type (id),
    FOREIGN KEY (user_id) REFERENCES accounts_customuser (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Custom user model and related tables
CREATE TABLE accounts_customuser (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    password VARCHAR(128) NOT NULL,
    last_login DATETIME NULL,
    is_superuser BOOLEAN NOT NULL,
    username VARCHAR(150) NOT NULL UNIQUE,
    first_name VARCHAR(150) NOT NULL,
    last_name VARCHAR(150) NOT NULL,
    email VARCHAR(254) NOT NULL,
    is_staff BOOLEAN NOT NULL,
    is_active BOOLEAN NOT NULL,
    date_joined DATETIME NOT NULL,
    role VARCHAR(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE accounts_adminprofile (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    user_id INT NOT NULL UNIQUE,
    FOREIGN KEY (user_id) REFERENCES accounts_customuser (id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE accounts_customerprofile (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    user_id INT NOT NULL UNIQUE,
    FOREIGN KEY (user_id) REFERENCES accounts_customuser (id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE accounts_customuser_groups (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    customuser_id INT NOT NULL,
    group_id INT NOT NULL,
    FOREIGN KEY (customuser_id) REFERENCES accounts_customuser (id) ON DELETE CASCADE,
    FOREIGN KEY (group_id) REFERENCES auth_group (id) ON DELETE CASCADE,
    UNIQUE (customuser_id, group_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE accounts_customuser_user_permissions (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    customuser_id INT NOT NULL,
    permission_id INT NOT NULL,
    FOREIGN KEY (customuser_id) REFERENCES accounts_customuser (id) ON DELETE CASCADE,
    FOREIGN KEY (permission_id) REFERENCES auth_permission (id) ON DELETE CASCADE,
    UNIQUE (customuser_id, permission_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Inventory tables
CREATE TABLE inventory_medicine (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    quantity INT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    mfg_date DATE NOT NULL,
    exp_date DATE NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE inventory_pharmacist (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    mobile_no VARCHAR(15) NOT NULL,
    address TEXT NOT NULL,
    pay DECIMAL(10, 2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE inventory_employee (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    mobile_no VARCHAR(15) NOT NULL,
    address TEXT NOT NULL,
    pay DECIMAL(10, 2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE inventory_cartitem (
    id INT AUTO_INCREMENT NOT NULL PRIMARY KEY,
    quantity INT NOT NULL DEFAULT 1,
    customer_id INT NOT NULL,
    medicine_id INT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES accounts_customerprofile (id) ON DELETE CASCADE,
    FOREIGN KEY (medicine_id) REFERENCES inventory_medicine (id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
SHOW TABLES;
SELECT * FROM django_migrations;
DELETE FROM django_migrations;