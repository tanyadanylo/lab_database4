CREATE DATABASE IF NOT EXISTS labwork3_spotify;
USE labwork3_spotify;


DROP TABLE IF EXISTS user_play_history;
DROP TABLE IF EXISTS user_current_play;
DROP TABLE IF EXISTS playlist_tracks;
DROP TABLE IF EXISTS track_artists;
DROP TABLE IF EXISTS artist_genres;
DROP TABLE IF EXISTS tracks;
DROP TABLE IF EXISTS playlists;
DROP TABLE IF EXISTS albums;
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS artists;
DROP TABLE IF EXISTS labels;
DROP TABLE IF EXISTS genres;


CREATE TABLE artists (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    country VARCHAR(50),
    debut_year YEAR,
    biography TEXT
);

CREATE TABLE labels (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    country VARCHAR(50),
    founded_year YEAR
);

CREATE TABLE genres (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(255)
);

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    full_name VARCHAR(120),
    email VARCHAR(150) NOT NULL UNIQUE,
    country VARCHAR(50),
    age INT,
    created_at DATETIME
);

CREATE TABLE albums (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    artist_id INT NOT NULL,
    label_id INT,
    release_year YEAR,
    total_tracks INT,
    FOREIGN KEY (artist_id) REFERENCES artists(id) ON DELETE CASCADE,
    FOREIGN KEY (label_id) REFERENCES labels(id) ON DELETE SET NULL
);

CREATE TABLE tracks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    duration_seconds INT NOT NULL,
    album_id INT NOT NULL,
    disc_number TINYINT DEFAULT 1,
    track_number TINYINT,
    explicit TINYINT(1) DEFAULT 0,
    FOREIGN KEY (album_id) REFERENCES albums(id) ON DELETE CASCADE
);


CREATE TABLE playlists (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    title VARCHAR(150) NOT NULL,
    description VARCHAR(255),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    is_public TINYINT(1) DEFAULT 1,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);


CREATE TABLE artist_genres (
    artist_id INT NOT NULL,
    genre_id INT NOT NULL,
    PRIMARY KEY (artist_id, genre_id),
    FOREIGN KEY (artist_id) REFERENCES artists(id) ON DELETE CASCADE,
    FOREIGN KEY (genre_id) REFERENCES genres(id) ON DELETE CASCADE
);

CREATE TABLE track_artists (
    track_id INT NOT NULL,
    artist_id INT NOT NULL,
    role VARCHAR(50) DEFAULT 'Main Artist',
    release_date DATE NULL,
    role_details VARCHAR(100) NULL,
    PRIMARY KEY (track_id, artist_id),
    FOREIGN KEY (track_id) REFERENCES tracks(id) ON DELETE CASCADE,
    FOREIGN KEY (artist_id) REFERENCES artists(id) ON DELETE CASCADE
);

CREATE TABLE playlist_tracks (
    playlist_id INT NOT NULL,
    track_id INT NOT NULL,
    position INT,
    added_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (playlist_id, track_id),
    FOREIGN KEY (playlist_id) REFERENCES playlists(id) ON DELETE CASCADE,
    FOREIGN KEY (track_id) REFERENCES tracks(id) ON DELETE CASCADE
);

CREATE TABLE user_current_play (
    user_id INT PRIMARY KEY,
    track_id INT NOT NULL,
    started_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    position_seconds INT DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (track_id) REFERENCES tracks(id) ON DELETE CASCADE
);

CREATE TABLE user_play_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    track_id INT NOT NULL,
    played_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    device VARCHAR(100),
    duration_listened_seconds INT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (track_id) REFERENCES tracks(id) ON DELETE CASCADE
);


CREATE INDEX ix_albums_release_year ON albums(release_year);
CREATE INDEX ix_users_country ON users(country);
CREATE INDEX ix_tracks_duration ON tracks(duration_seconds);
CREATE INDEX idx_tracks_title ON tracks(title);
CREATE INDEX idx_artists_name ON artists(name);
CREATE INDEX idx_playlists_title ON playlists(title);



INSERT INTO genres (name, description) VALUES
('Pop', 'Popular music'), ('Rock', 'A broad genre...'), ('R&B', 'Rhythm and blues'), ('Electronic', 'Electronic music'), ('Alternative Rock', 'A category of rock'), ('Hip-Hop', 'Hip hop music'), ('Classical', 'Art music'), ('Jazz', 'Jazz music'),
('Metal', 'Heavy metal'), ('Folk', 'Traditional folk music'), ('Emo Rap', 'Fusion of hip hop and emo'), ('Reggaeton', 'Latin music genre'), ('Pop-Punk', 'Fusion genre'), ('Indie', 'Independent music'), ('Soul', 'Soul music'), ('Trap', 'Trap music');

INSERT INTO labels (name, country, founded_year) VALUES
('XO', 'Canada', 2011),
('Republic Records', 'USA', 1995),
('OVO Sound', 'Canada', 2012),
('Interscope Records', 'USA', 1990),
('Warner Records', 'USA', 1994),
('Asylum Records', 'USA', 1971),
('Geffen Records', 'USA', 1980),
('Parkwood Entertainment', 'USA', 2010),
('Cactus Jack Records', 'USA', 2017),
('ENKO', 'Ukraine', 2020),
('First Access Entertainment', 'USA', 2015),
('Grade A Productions', 'USA', 2017),
('Bad Vibes Forever', 'USA', 2018),
('Rimas Entertainment', 'Puerto Rico', 2014),
('Apple Records', 'UK', 1999),
('Columbia Records', 'USA', 1989);


INSERT INTO artists (id, name, country, debut_year, biography) VALUES
(1, 'The Weeknd', 'Canada', 2010, 'Abel Makkonen Tesfaye...'),
(2, 'Taylor Swift', 'USA', 2006, 'American singer-songwriter...'),
(3, 'Bad Bunny', 'Puerto Rico', 2016, 'Benito Antonio Martínez Ocasio...'),
(4, 'Drake', 'Canada', 2006, 'Aubrey Drake Graham...'),
(5, 'Billie Eilish', 'USA', 2015, 'Billie Eilish Pirate Baird O''Connell...'),
(6, 'Dua Lipa', 'UK', 2015, 'English and Albanian singer...'),
(7, 'Ed Sheeran', 'UK', 2004, 'English singer-songwriter...'),
(8, 'Olivia Rodrigo', 'USA', 2015, 'American singer-songwriter and actress...'),
(9, 'Beyoncé', 'USA', 1997, 'American singer, songwriter, and actress...'),
(10, 'Travis Scott', 'USA', 2008, 'Jacques Bermon Webster II...'),
(11, 'Ariana Grande', 'USA', 2008, 'American singer, songwriter, and actress...'),
(12, 'DOROFEEVA', 'Ukraine', 2010, 'Nadiia Volodymyrivna Dorofiieva...'),
(13, 'Lil Peep', 'USA', 2014, 'Gustav Elijah Åhr, figure of emo rap...'),
(14, 'Juice WRLD', 'USA', 2015, 'Jarad Anthony Higgins, mix of emo rap...'),
(15, 'XXXTENTACION', 'USA', 2013, 'Jahseh Dwayne Ricardo Onfroy, influential figure...'),
(16, 'The Beatles', 'UK', 1960, 'English rock band formed in Liverpool...');


INSERT INTO users (username, full_name, email, country, age, created_at) VALUES
('sviat_h', 'Гриценко Святослав', 'hrytsenko@example.com', 'Ukraine', 21, '2023-01-15 10:30:12'),
('rom_zhur', 'Журавський Роман', 'zhuravskyi@example.com', 'Ukraine', 22, '2023-01-16 11:45:30'),
('vera_k', 'Корбут Віра', 'korbut@example.com', 'Ukraine', 20, '2023-02-10 09:15:05'),
('agata_p', 'Проценко Агата', 'protsenko@example.com', 'Ukraine', 21, '2023-02-11 14:00:55'),
('anna_boyko', 'Бойко Анна-Марія', 'boyko@example.com', 'Ukraine', 19, '2023-03-01 16:22:10'),
('oleksiy_i', 'Іваненко Олексій', 'ivanenko@example.com', 'Ukraine', 33, '2023-03-02 18:30:00'),
('iryna_p', 'Петренко Ірина', 'petrenko@example.com', 'Ukraine', 28, '2023-04-05 08:00:21'),
('andriy_k', 'Ковальчук Андрій', 'kovalchuk@example.com', 'Poland', 41, '2023-04-06 12:10:45'),
('tetyana_m', 'Мельник Тетяна', 'melnyk@example.com', 'Germany', 26, '2023-05-10 10:05:33'),
('oleh_sh', 'Шевченко Олег', 'shevchenko@example.com', 'Ukraine', 38, '2023-05-11 11:20:18'),
('mariia_l', 'Лисенко Марія', 'lysenko@example.com', 'USA', 24, '2023-06-15 13:00:00'),
('ihor_t', 'Ткаченко Ігор', 'tkachenko@example.com', 'Canada', 30, '2023-06-16 14:40:02'),
('viktoriia_s', 'Савчук Вікторія', 'savchuk@example.com', 'Ukraine', 22, '2023-07-20 09:30:11'),
('yevhen_p', 'Пономаренко Євген', 'ponomarenko@example.com', 'Poland', 19, '2023-07-21 10:55:59'),
('daryna_k', 'Кравченко Дарина', 'kravchenko@example.com', 'USA', 27, '2023-08-25 15:15:15'),
('denys_b', 'Бондаренко Денис', 'bondarenko@example.com', 'Ukraine', 35, '2023-08-26 16:25:25'),
('pavlo_s', 'Сидоренко Павло', 'sydorenko@example.com', 'Ukraine', 45, '2023-09-01 17:00:00'),
('olha_v', 'Василенко Ольга', 'vasylenko@example.com', 'USA', 23, '2023-09-02 18:05:06'),
('maksym_z', 'Захарченко Максим', 'zakharenko@example.com', 'Germany', 29, '2023-10-05 19:10:11'),
('alina_p', 'Павленко Аліна', 'pavlenko@example.com', 'Ukraine', 18, '2023-10-06 20:15:16'),
('ivan_m', 'Мороз Іван', 'moroz@example.com', 'Poland', 31, '2023-11-10 21:20:21'),
('sofiia_r', 'Романенко Софія', 'romanenko@example.com', 'Ukraine', 26, '2023-11-11 22:25:26'),
('nazar_t', 'Тарасенко Назар', 'tarasenko@example.com', 'Ukraine', 39, '2023-12-15 23:30:31'),
('yana_m', 'Марченко Яна', 'marchenko@example.com', 'Canada', 24, '2023-12-16 00:35:36'),
('dmytro_l', 'Левченко Дмитро', 'levchenko@example.com', 'USA', 36, '2024-01-20 01:40:41'),
('vitaliy_kh', 'Харченко Віталій', 'kharchenko@example.com', 'Ukraine', 42, '2024-01-21 02:45:46'),
('svitlana_v', 'Вовк Світлана', 'vovk@example.com', 'Germany', 20, '2024-02-25 03:50:51'),
('artem_k', 'Колесник Артем', 'kolesnyk@example.com', 'Ukraine', 27, '2024-02-26 04:55:56'),
('ilona_m', 'Микитенко Ілона', 'mykytenko@example.com', 'Poland', 25, '2024-03-30 05:00:01'),
('ruslan_o', 'Остапенко Руслан', 'ostapenko@example.com', 'Ukraine', 32, '2024-03-31 06:05:06'),
('serhiy_p', 'Поляков Сергій', 'polyakov@example.com', 'USA', 48, '2024-04-01 07:10:11'),
('viktor_f', 'Філіпенко Віктор', 'filipenko@example.com', 'Ukraine', 22, '2024-04-02 08:15:16'),
('olena_h', 'Гончарук Олена', 'honcharuk@example.com', 'Canada', 29, '2024-05-05 09:20:21'),
('bohdan_k', 'Кузьменко Богдан', 'kuzmenko@example.com', 'Ukraine', 34, '2024-05-06 10:25:26'),
('maryna_t', 'Тищенко Марина', 'tyshchenko@example.com', 'Germany', 23, '2024-06-10 11:30:31'),
('yuriy_b', 'Білоус Юрій', 'bilous@example.com', 'Poland', 37, '2024-06-11 12:35:36'),
('oksana_y', 'Яковенко Оксана', 'yakovenko@example.com', 'Ukraine', 41, '2024-07-15 13:40:41'),
('lesia_k', 'Кравчук Леся', 'kravchuk@example.com', 'USA', 28, '2024-07-16 14:45:46'),
('kyrylo_v', 'Волошин Кирило', 'voloshyn@example.com', 'Ukraine', 20, '2024-08-20 15:50:51'),
('oleksandra_k', 'Коваль Олександра', 'koval@example.com', 'Ukraine', 30, '2024-08-21 16:55:56'),
('maksym_d', 'Даниленко Максим', 'danylenko@example.com', 'Canada', 26, '2024-09-25 17:00:01'),
('yevheniia_s', 'Сорока Євгенія', 'soroka@example.com', 'Ukraine', 24, '2024-09-26 18:05:06'),
('roman_l', 'Литвиненко Роман', 'lytvynenko@example.com', 'Germany', 33, '2024-10-30 19:10:11'),
('anastasiia_m', 'Мазур Анастасія', 'mazur@example.com', 'USA', 29, '2024-10-31 20:15:16'),
('illia_f', 'Федоренко Ілля', 'fedorenko@example.com', 'Poland', 40, '2024-11-01 21:20:21'),
('valeriy_sh', 'Швець Валерій', 'shvets@example.com', 'Ukraine', 21, '2024-11-02 22:25:26'),
('nataliia_k', 'Козак Наталія', 'kozak@example.com', 'Ukraine', 23, '2024-12-05 23:30:31'),
('artur_s', 'Степаненко Артур', 'stepanenko@example.com', 'Ukraine', 31, '2024-12-06 00:35:36'),
('yana_k', 'Калініченко Яна', 'kalinichenko@example.com', 'Germany', 28, '2025-01-10 01:40:41'),
('vladyslav_h', 'Гуменюк Владислав', 'humeniuk@example.com', 'USA', 39, '2025-01-11 02:45:46');

INSERT INTO albums (id, title, artist_id, label_id, release_year, total_tracks) VALUES
(1, 'After Hours', 1, 1, 2020, 14),
(2, 'Midnights', 2, 2, 2022, 13),
(3, 'Un Verano Sin Ti', 3, 14, 2022, 23),
(4, 'Certified Lover Boy', 4, 3, 2021, 21),
(5, 'Happier Than Ever', 5, 4, 2021, 16),
(6, 'Future Nostalgia', 6, 5, 2020, 11),
(7, '÷ (Divide)', 7, 6, 2017, 16),
(8, 'SOUR', 8, 7, 2021, 11),
(9, 'RENAISSANCE', 9, 8, 2022, 16),
(10, 'ASTROWORLD', 10, 9, 2018, 17),
(11, 'thank u, next', 11, 2, 2019, 12),
(12, 'sensi', 12, 10, 2021, 7),
(13, 'Come Over When You''re Sober, Pt. 1', 13, 11, 2017, 7),
(14, 'Legends Never Die', 14, 12, 2020, 21),
(15, '?', 15, 13, 2018, 18),
(16, 'Abbey Road', 16, 15, 1969, 17),
(17, 'Dawn FM', 1, 1, 2022, 16),
(18, 'Starboy', 1, 1, 2016, 18),
(19, 'Folklore', 2, 2, 2020, 16),
(20, '1989 (Taylor''s Version)', 2, 2, 2023, 21),
(21, 'Scorpion', 4, 3, 2018, 25),
(22, 'WHEN WE ALL FALL ASLEEP, WHERE DO WE GO?', 5, 4, 2019, 14);


INSERT INTO tracks (id, title, duration_seconds, album_id, disc_number, track_number, explicit) VALUES
(1, 'Blinding Lights', 200, 1, 1, 9, 0),
(2, 'Save Your Tears', 215, 1, 1, 11, 0),
(3, 'Anti-Hero', 200, 2, 1, 3, 0),
(4, 'Lavender Haze', 202, 2, 1, 1, 1),
(5, 'Moscow Mule', 245, 3, 1, 2, 1),
(6, 'Tití Me Preguntó', 243, 3, 1, 4, 1),
(7, 'Way 2 Sexy', 257, 4, 1, 2, 1),
(8, 'Fair Trade', 291, 4, 1, 6, 1),
(9, 'Happier Than Ever', 298, 5, 1, 15, 1),
(10, 'bad guy', 194, 22, 1, 1, 1),
(11, 'Levitating', 203, 6, 1, 6, 0),
(12, 'Don''t Start Now', 183, 6, 1, 2, 0),
(13, 'Shape of You', 233, 7, 1, 4, 0),
(14, 'Perfect', 263, 7, 1, 5, 0),
(15, 'good 4 u', 178, 8, 1, 2, 1),
(16, 'drivers license', 242, 8, 1, 1, 1),
(17, 'BREAK MY SOUL', 278, 9, 1, 6, 0),
(18, 'CUFF IT', 225, 9, 1, 7, 1),
(19, 'SICKO MODE', 312, 10, 1, 3, 1),
(20, 'STARGAZING', 270, 10, 1, 1, 1),
(21, '7 rings', 178, 11, 1, 8, 1),
(22, 'thank u, next', 207, 11, 1, 12, 1),
(23, 'gorit', 180, 12, 1, 1, 0),
(24, 'raznotsvetnaya', 185, 12, 1, 2, 0),
(25, 'Save That Shit', 231, 13, 1, 4, 1),
(26, 'Awful Things', 214, 13, 1, 5, 1),
(27, 'Wishing Well', 194, 14, 1, 10, 1),
(28, 'Righteous', 216, 14, 1, 3, 1),
(29, 'SAD!', 166, 15, 1, 2, 1),
(30, 'Moonlight', 135, 15, 1, 5, 1),
(31, 'Come Together', 259, 16, 1, 1, 0),
(32, 'Here Comes The Sun', 185, 16, 1, 7, 0),
(33, 'Sacrifice', 194, 17, 1, 2, 0),
(34, 'Is There Someone Else?', 219, 17, 1, 10, 1),
(35, 'Starboy', 230, 18, 1, 1, 1),
(36, 'I Feel It Coming', 269, 18, 1, 18, 0),
(37, 'cardigan', 239, 19, 1, 2, 0),
(38, 'exile', 285, 19, 1, 4, 0),
(39, 'Shake It Off', 219, 20, 1, 6, 0),
(40, 'Blank Space', 231, 20, 1, 2, 0),
(41, 'God''s Plan', 198, 21, 1, 5, 1),
(42, 'In My Feelings', 217, 21, 1, 9, 1),
(43, 'when the party''s over', 196, 22, 1, 2, 0);


INSERT INTO playlists (user_id, title, description, created_at, is_public) VALUES
(1, 'Driving Mix', 'Music for the road', '2025-10-20 10:30:00', 1),
(2, 'Workout', 'Gym time!', '2025-10-21 11:00:00', 1),
(3, 'Sad Vibes', 'For rainy days', '2025-09-15 14:22:00', 0),
(1, 'Sviatoslavs Deep Cuts', 'My secret favs', '2025-10-22 10:00:00', 0),
(4, 'Hip-Hop Essentials', 'Top tracks', '2025-08-01 19:05:00', 1),
(5, 'Study Session', 'Lofi and calm music', '2025-10-18 20:00:00', 1),
(6, 'Pop Hits 2020s', 'Best of 2020-2025', '2025-07-30 09:15:00', 1),
(5, 'Annas Party', 'For the weekend', '2025-10-22 12:00:00', 1),
(7, 'Ukrainian Top', 'Top UA', '2025-10-21 12:00:00', 1),
(8, 'Emo Rap', 'Sad rap hits', '2025-05-05 05:05:05', 1),
(9, 'Chill Beats', 'relax/study', '2025-04-10 23:30:00', 0),
(10, 'Party Time', 'Lets go!', '2025-10-17 22:00:00', 1),
(11, '90s Rock', 'Classic rock', '2025-03-12 18:45:00', 1),
(12, 'K-Pop Faves', 'My favorites', '2025-10-01 13:13:13', 1),
(13, 'Reggaeton Party', 'Dale!', '2025-10-19 21:00:00', 1),
(14, 'R&B Classics', 'Old school R&B', '2025-02-14 16:00:00', 1),
(15, 'Gym Motivation', 'Go hard!', '2025-10-20 08:00:00', 1),
(16, 'Late Night Drive', 'Vibes for user 16', '2025-10-21 02:30:00', 1),
(3, 'Viras Chill Mix', 'Relaxing', '2025-10-22 11:00:00', 1),
(1, 'Sviatoslavs Gym', 'Workout beats', '2025-10-22 13:00:00', 1),
(10, 'Olegs 90s', 'Old school', '2025-10-22 14:00:00', 1);


INSERT INTO artist_genres (artist_id, genre_id) VALUES
(1, 1), (1, 3), (1, 15), (2, 1), (2, 10), (3, 12), (3, 16), (4, 6), (4, 3), (5, 1), (5, 5), (5, 14),
(6, 1), (6, 4), (7, 1), (7, 10), (8, 1), (8, 13), (9, 3), (9, 1), (9, 15), (10, 6), (10, 16),
(11, 1), (11, 3), (12, 1), (12, 4), (13, 11), (13, 6), (13, 5), (14, 11), (14, 6), (15, 11), (15, 6), (15, 16), (16, 2);


INSERT INTO track_artists (track_id, artist_id, role, release_date, role_details) VALUES
(1, 1, 'Main Artist', '2019-11-29', 'Performer'),
(2, 1, 'Main Artist', '2020-03-20', 'Songwriter'),
(3, 2, 'Main Artist', '2022-10-21', 'Producer'),
(4, 2, 'Main Artist', '2022-10-21', 'Songwriter'),
(5, 3, 'Main Artist', '2022-05-06', 'Performer'),
(6, 3, 'Main Artist', '2022-05-06', 'Songwriter'),
(7, 4, 'Main Artist', '2021-09-03', 'Producer'),
(7, 10, 'Featured Artist', '2021-09-03', 'Performer'),
(8, 4, 'Main Artist', '2021-09-03', 'Performer'),
(9, 5, 'Main Artist', '2021-07-30', 'Songwriter'),
(10, 5, 'Main Artist', '2019-03-28', 'Producer'),
(11, 6, 'Main Artist', '2020-03-27', 'Performer'),
(12, 6, 'Main Artist', '2019-10-31', 'Songwriter'),
(13, 7, 'Main Artist', '2017-01-06', 'Performer'),
(14, 7, 'Main Artist', '2017-03-03', 'Songwriter'),
(15, 8, 'Main Artist', '2021-05-14', 'Songwriter'),
(16, 8, 'Main Artist', '2021-01-08', 'Performer'),
(17, 9, 'Main Artist', '2022-06-20', 'Producer'),
(18, 9, 'Main Artist', '2022-07-29', 'Performer'),
(19, 10, 'Main Artist', '2018-08-03', 'Producer'),
(19, 4, 'Featured Artist', '2018-08-03', 'Performer'),
(20, 10, 'Main Artist', '2018-08-03', 'Performer'),
(21, 11, 'Main Artist', '2019-01-18', 'Songwriter'),
(22, 11, 'Main Artist', '2018-11-03', 'Performer'),
(23, 12, 'Main Artist', '2021-03-05', 'Composer'),
(24, 12, 'Main Artist', '2021-09-17', 'Performer'),
(25, 13, 'Main Artist', '2017-08-15', 'Producer'),
(26, 13, 'Main Artist', '2017-08-15', 'Songwriter'),
(27, 14, 'Main Artist', '2020-07-10', 'Performer'),
(28, 14, 'Main Artist', '2020-04-24', 'Songwriter'),
(29, 15, 'Main Artist', '2018-03-02', 'Producer'),
(30, 15, 'Main Artist', '2018-03-16', 'Songwriter'),
(31, 16, 'Main Artist', '1969-09-26', 'Composer'),
(32, 16, 'Main Artist', '1969-09-26', 'Songwriter'),
(33, 1, 'Main Artist', '2022-01-07', 'Performer'),
(34, 1, 'Main Artist', '2022-01-07', 'Songwriter'),
(35, 1, 'Main Artist', '2016-09-28', 'Performer'),
(36, 1, 'Main Artist', '2016-11-25', 'Songwriter'),
(37, 2, 'Main Artist', '2020-07-24', 'Producer'),
(38, 2, 'Main Artist', '2020-07-24', 'Songwriter'),
(39, 2, 'Main Artist', '2023-10-27', 'Performer'),
(40, 2, 'Main Artist', '2023-10-27', 'Producer'),
(41, 4, 'Main Artist', '2018-01-19', 'Performer'),
(42, 4, 'Main Artist', '2018-06-29', 'Songwriter'),
(43, 5, 'Main Artist', '2019-03-28', 'Songwriter');


INSERT INTO playlist_tracks (playlist_id, track_id, position, added_at) VALUES
(1, 1, 1, '2025-10-20 10:30:15'), (1, 11, 2, '2025-10-20 10:30:45'), (1, 13, 3, '2025-10-20 10:31:02'), (1, 19, 4, '2025-10-20 10:32:00'), (1, 7, 5, '2025-10-20 10:33:00'),
(2, 7, 1, '2025-10-21 11:00:10'), (2, 19, 2, '2025-10-21 11:01:30'), (2, 15, 3, '2025-10-21 11:02:05'), (2, 1, 4, '2025-10-21 11:03:00'),
(3, 2, 1, '2025-09-15 14:22:18'), (3, 16, 2, '2025-09-15 14:23:00'), (3, 25, 3, '2025-09-15 14:23:55'), (3, 29, 4, '2025-09-15 14:24:30'),
(4, 2, 1, '2025-10-22 10:01:00'), (4, 16, 2, '2025-10-22 10:02:00'), (4, 30, 3, '2025-10-22 10:03:00'),
(5, 7, 1, '2025-08-01 19:05:22'), (5, 19, 2, '2025-08-01 19:06:10'), (5, 27, 3, '2025-08-01 19:07:00'), (5, 29, 4, '2025-08-01 19:08:00'), (5, 8, 5, '2025-08-01 19:09:00'),
(7, 23, 1, '2025-10-21 12:00:15'), (7, 24, 2, '2025-10-21 12:01:00'),
(8, 25, 1, '2025-05-05 05:05:10'), (8, 26, 2, '2025-05-05 05:06:15'), (8, 27, 3, '2025-05-05 05:07:20'), (8, 28, 4, '2025-05-05 05:08:25'), (8, 29, 5, '2025-05-05 05:09:00'),
(13, 5, 1, '2025-10-19 21:00:30'), (13, 6, 2, '2025-10-19 21:01:10'),
(19, 9, 1, '2025-10-22 11:01:00'), (19, 32, 2, '2025-10-22 11:02:00'), (19, 2, 3, '2025-10-22 11:03:00'),
(20, 11, 1, '2025-10-22 12:01:00'), (20, 17, 2, '2025-10-22 12:02:00'), (20, 1, 3, '2025-10-22 12:03:00'),
(21, 7, 1, '2025-10-22 13:01:00'), (21, 19, 2, '2025-10-22 13:02:00');


INSERT INTO user_play_history (user_id, track_id, played_at, device, duration_listened_seconds) VALUES
(1, 1, '2025-10-21 08:30:00', 'iPhone 15', 200),
(1, 11, '2025-10-21 08:33:20', 'iPhone 15', 203),
(1, 13, '2025-10-21 08:36:43', 'iPhone 15', 233),
(1, 19, '2025-10-21 09:00:10', 'Web Player', 312),
(1, 7, '2025-10-21 09:05:22', 'Web Player', 257),
(2, 23, '2025-10-20 14:00:00', 'Web Player', 180),
(2, 24, '2025-10-20 14:03:00', 'Web Player', 185),
(2, 25, '2025-10-20 14:06:05', 'Android', 231),
(3, 7, '2025-10-19 19:00:00', 'Android', 257),
(3, 19, '2025-10-19 19:04:17', 'Android', 312),
(3, 27, '2025-10-19 19:09:29', 'iPhone 14', 194),
(3, 2, '2025-10-22 15:00:00', 'Android', 215),
(3, 16, '2025-10-22 15:03:35', 'Android', 242),
(4, 23, '2025-10-21 10:00:00', 'Web Player', 180),
(4, 24, '2025-10-21 10:03:00', 'Web Player', 185),
(4, 7, '2025-10-22 16:00:00', 'Web Player', 250),
(5, 3, '2025-10-18 15:00:00', 'Desktop App', 200),
(5, 9, '2025-10-18 15:03:20', 'Desktop App', 298),
(5, 11, '2025-10-18 15:08:18', 'Desktop App', 203),
(5, 17, '2025-10-22 17:00:00', 'Desktop App', 278),
(6, 23, '2025-10-21 13:00:00', 'iPhone 15', 180),
(7, 25, '2025-10-17 17:00:00', 'Web Player', 231),
(7, 27, '2025-10-17 17:03:51', 'Web Player', 194),
(8, 25, '2025-10-22 18:00:00', 'Android', 230),
(8, 26, '2025-10-22 18:03:50', 'Android', 214),
(9, 32, '2025-10-22 19:00:00', 'iPhone 16', 185),
(10, 14, '2025-10-22 19:03:05', 'Web Player', 263),
(10, 31, '2025-10-22 19:07:28', 'Web Player', 259),
(11, 7, '2025-10-22 20:00:00', 'Desktop App', 257),
(12, 9, '2025-10-22 20:04:17', 'Desktop App', 298),
(13, 29, '2025-10-16 22:00:00', 'Android', 166),
(13, 30, '2025-10-16 22:02:46', 'Android', 135),
(13, 25, '2025-10-22 21:00:00', 'Android', 231),
(14, 27, '2025-10-15 11:00:00', 'iPhone 15', 194),
(14, 17, '2025-10-22 21:05:00', 'iPhone 15', 278),
(15, 3, '2025-10-22 21:10:00', 'Web Player', 200),
(16, 31, '2025-10-22 21:13:20', 'Web Player', 259),
(17, 1, '2025-10-22 10:00:00', 'Desktop App', 150),
(18, 5, '2025-10-22 10:05:00', 'Android', 200),
(20, 11, '2025-10-22 22:00:00', 'iPhone 14', 203),
(21, 13, '2025-10-22 22:03:23', 'Android', 233),
(25, 10, '2025-10-22 10:10:00', 'Web Player', 180),
(30, 22, '2025-10-22 10:15:00', 'iPhone 16', 210),
(31, 1, '2025-10-22 22:10:00', 'Desktop App', 200),
(35, 15, '2025-10-22 22:15:00', 'Web Player', 178),
(40, 24, '2025-10-22 22:20:00', 'Android', 185),
(41, 7, '2025-10-22 22:25:00', 'iPhone 15', 257),
(45, 32, '2025-10-22 10:20:00', 'Desktop App', 185),
(48, 19, '2025-10-22 22:30:00', 'Web Player', 312),
(50, 5, '2025-10-22 22:35:00', 'Desktop App', 245);

INSERT INTO user_current_play (user_id, track_id, started_at, position_seconds) VALUES
(1, 1, '2025-10-21 21:27:00', 45),
(2, 5, '2025-10-21 21:26:00', 80),
(3, 19, '2025-10-21 21:25:00', 120),
(4, 23, '2025-10-21 21:24:30', 60),
(5, 10, '2025-10-21 21:27:30', 25),
(6, 12, '2025-10-21 21:28:00', 150),
(7, 25, '2025-10-21 21:26:15', 33),
(8, 30, '2025-10-21 21:22:00', 90),
(9, 22, '2025-10-21 21:25:45', 42),
(10, 14, '2025-10-21 21:27:10', 180),
(11, 7, '2025-10-21 21:26:50', 12),
(12, 9, '2025-10-21 21:23:00', 200),
(13, 28, '2025-10-21 21:25:20', 55),
(14, 17, '2025-10-21 21:26:30', 73),
(15, 3, '2025-10-21 21:27:45', 88),
(16, 31, '2025-10-21 21:21:00', 15);