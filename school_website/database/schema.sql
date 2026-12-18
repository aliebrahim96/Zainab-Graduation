-- Private School Website — MySQL schema
-- Import via phpMyAdmin (XAMPP) or: mysql -u root -p < database/schema.sql

CREATE DATABASE IF NOT EXISTS school_management
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE school_management;

-- Registered users (registration / login)
CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(120) NOT NULL,
  email VARCHAR(120) NOT NULL UNIQUE,
  phone VARCHAR(30) NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Teaching staff (bilingual content)
CREATE TABLE IF NOT EXISTS teachers (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name_en VARCHAR(120) NOT NULL,
  name_ar VARCHAR(120) NOT NULL,
  subject_en VARCHAR(100) NOT NULL,
  subject_ar VARCHAR(100) NOT NULL,
  qualification VARCHAR(200) NOT NULL,
  image VARCHAR(255) NOT NULL DEFAULT 'images/teachers/placeholder.jpg',
  bio_en TEXT NOT NULL,
  bio_ar TEXT NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Contact form submissions
CREATE TABLE IF NOT EXISTS contact_messages (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(120) NOT NULL,
  email VARCHAR(120) NOT NULL,
  subject VARCHAR(200) NOT NULL,
  message TEXT NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Sample teachers (safe to re-run only on empty DB; truncate first if re-importing)
INSERT INTO teachers (name_en, name_ar, subject_en, subject_ar, qualification, image, bio_en, bio_ar) VALUES
(
  'Dr. Sarah Mitchell',
  'د. سارة ميتشيل',
  'Mathematics',
  'الرياضيات',
  'Ph.D. in Mathematics Education',
  'images/teachers/teacher1.svg',
  'Dr. Mitchell has taught mathematics for over fifteen years and enjoys helping students build confidence through problem-solving.',
  'تتمتع د. ميتشيل بخبرة تزيد عن خمس عشرة سنة في تدريس الرياضيات، وتسعى لبناء ثقة الطلاب من خلال حل المسائل.'
),
(
  'Mr. Ahmed Al-Rashid',
  'أ. أحمد الراشد',
  'Science',
  'العلوم',
  'M.Sc. in Physics',
  'images/teachers/teacher2.svg',
  'Mr. Al-Rashid brings laboratory science to life with hands-on experiments and clear explanations of natural phenomena.',
  'يجعل أ. الراشد العلوم حية من خلال التجارب العملية وشرح الظواهر الطبيعية بوضوح.'
),
(
  'Ms. Layla Hassan',
  'أ. ليلى حسن',
  'English Language',
  'اللغة الإنجليزية',
  'B.A. in English Literature, CELTA',
  'images/teachers/teacher3.svg',
  'Ms. Hassan focuses on reading, writing, and communication skills so students can express themselves clearly in English.',
  'تركز أ. حسن على القراءة والكتابة ومهارات التواصل لتمكين الطلاب من التعبير بوضوح بالإنجليزية.'
),
(
  'Mr. James Cooper',
  'أ. جيمس كوبر',
  'Physical Education',
  'التربية البدنية',
  'B.Ed. in Sports Science',
  'images/teachers/teacher4.svg',
  'Mr. Cooper promotes teamwork, healthy habits, and inclusive sports activities for every student.',
  'يشجع أ. كوبر العمل الجماعي والعادات الصحية والأنشطة الرياضية الشاملة لجميع الطلاب.'
);