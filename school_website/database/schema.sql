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

-- Student portal: class schedules, exams, evaluations (stage: primary, preparatory, secondary)
CREATE TABLE IF NOT EXISTS class_schedules (
  id INT AUTO_INCREMENT PRIMARY KEY,
  stage VARCHAR(20) NOT NULL,
  day_en VARCHAR(20) NOT NULL,
  day_ar VARCHAR(20) NOT NULL,
  period_number INT NOT NULL,
  subject_en VARCHAR(100) NOT NULL,
  subject_ar VARCHAR(100) NOT NULL,
  time_slot VARCHAR(30) NOT NULL,
  room VARCHAR(50) NOT NULL DEFAULT '—',
  INDEX idx_schedules_stage (stage)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS exams (
  id INT AUTO_INCREMENT PRIMARY KEY,
  stage VARCHAR(20) NOT NULL,
  subject_en VARCHAR(100) NOT NULL,
  subject_ar VARCHAR(100) NOT NULL,
  exam_date DATE NOT NULL,
  exam_time VARCHAR(20) NOT NULL,
  location_en VARCHAR(120) NOT NULL,
  location_ar VARCHAR(120) NOT NULL,
  INDEX idx_exams_stage (stage)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS student_evaluations (
  id INT AUTO_INCREMENT PRIMARY KEY,
  stage VARCHAR(20) NOT NULL,
  title_en VARCHAR(150) NOT NULL,
  title_ar VARCHAR(150) NOT NULL,
  eval_date DATE NOT NULL,
  weight VARCHAR(20) NOT NULL DEFAULT '—',
  description_en VARCHAR(255) NOT NULL,
  description_ar VARCHAR(255) NOT NULL,
  INDEX idx_evaluations_stage (stage)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Portal sample rows: run `python init_db.py` or `python sync_portal.py` after creating tables.

-- Sample teachers (safe to re-run only on empty DB; truncate first if re-importing)
INSERT INTO teachers (name_en, name_ar, subject_en, subject_ar, qualification, image, bio_en, bio_ar) VALUES
(
  'Dr. Nour Hassan',
  'د. نور حسن',
  'Mathematics',
  'الرياضيات',
  'Ph.D., Faculty of Education, Cairo University',
  'images/teachers/teacher1.svg',
  'Dr. Nour has taught mathematics in Cairo for over fifteen years and helps students grow through clear explanations and steady practice.',
  'تدرّس د. نور الرياضيات في القاهرة منذ أكثر من خمس عشرة سنة، وتساعد الطلاب على التقدم بشرح واضح وتدريب مستمر.'
),
(
  'Mr. Mahmoud Farouk',
  'أ. محمود فاروق',
  'Science',
  'العلوم',
  'M.Sc. in Physics, Ain Shams University',
  'images/teachers/teacher2.svg',
  'Mr. Mahmoud connects science to everyday life in Egypt through lab work and experiments students can relate to.',
  'يربط أ. محمود العلوم بحياة الطلاب اليومية عبر التجارب العملية والأنشطة المخبرية الممتعة.'
),
(
  'Ms. Yasmine Adel',
  'أ. ياسمين عادل',
  'Arabic Language',
  'اللغة العربية',
  'B.A. in Arabic Literature, Alexandria University',
  'images/teachers/teacher3.svg',
  'Ms. Yasmine develops reading, writing, and expression skills with a focus on Modern Standard Arabic and Egyptian cultural texts.',
  'تنمّي أ. ياسمين مهارات القراءة والكتابة والتعبير مع اهتمام بالنصوص العربية والثقافة المصرية.'
),
(
  'Mr. Karim Saeed',
  'أ. كريم سعيد',
  'Physical Education',
  'التربية البدنية',
  'B.Ed. in Physical Education, Helwan University',
  'images/teachers/teacher4.svg',
  'Mr. Karim encourages teamwork, fitness, and fair play through sports programs suited to every student.',
  'يشجع أ. كريم العمل الجماعي واللياقة واللعب النظيف من خلال برامج رياضية تناسب جميع الطلاب.'
);