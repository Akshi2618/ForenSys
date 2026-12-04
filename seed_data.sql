-- ============================================================
-- seed_data.sql
-- ForenSys_db — Comprehensive Seed Data with Granular RBAC Permissions
-- ============================================================

USE ForenSys_db;
SET FOREIGN_KEY_CHECKS = 0;

-- Clear existing data in correct FK order
DELETE FROM AuditLog;
DELETE FROM Document;
DELETE FROM PMRecord;
DELETE FROM PostmortemCase;
DELETE FROM ChainOfCustody;
DELETE FROM Evidence;
DELETE FROM CourtDocument;
DELETE FROM MedicoLegalReport;
DELETE FROM LaboratoryTest;
DELETE FROM Review;
DELETE FROM Referral;
DELETE FROM MLEFRecord;
DELETE FROM Examination;
DELETE FROM ClinicalCase;
DELETE FROM Patient;
DELETE FROM User;
DELETE FROM Staff;
DELETE FROM RolePermission;
DELETE FROM Permission;
DELETE FROM Role;

ALTER TABLE Role AUTO_INCREMENT = 1;
ALTER TABLE Permission AUTO_INCREMENT = 1;
ALTER TABLE Staff AUTO_INCREMENT = 1;
ALTER TABLE User AUTO_INCREMENT = 1;
ALTER TABLE Patient AUTO_INCREMENT = 1;
ALTER TABLE ClinicalCase AUTO_INCREMENT = 1;
ALTER TABLE Examination AUTO_INCREMENT = 1;
ALTER TABLE MLEFRecord AUTO_INCREMENT = 1;
ALTER TABLE Referral AUTO_INCREMENT = 1;
ALTER TABLE Review AUTO_INCREMENT = 1;
ALTER TABLE LaboratoryTest AUTO_INCREMENT = 1;
ALTER TABLE MedicoLegalReport AUTO_INCREMENT = 1;
ALTER TABLE CourtDocument AUTO_INCREMENT = 1;
ALTER TABLE Evidence AUTO_INCREMENT = 1;
ALTER TABLE ChainOfCustody AUTO_INCREMENT = 1;
ALTER TABLE PostmortemCase AUTO_INCREMENT = 1;
ALTER TABLE PMRecord AUTO_INCREMENT = 1;
ALTER TABLE Document AUTO_INCREMENT = 1;
ALTER TABLE AuditLog AUTO_INCREMENT = 1;

-- ============================================================
-- 1. ROLES (7 Distinct Hospital Roles)
-- ============================================================
INSERT INTO Role (RoleID, RoleName, Description) VALUES
(1, 'Admin',                  'System Administrator — Manages users, staff, audit logs, and backups'),
(2, 'JudicialMedicalOfficer', 'JMO — Examines clinical cases, issues MLEF, prepares court reports'),
(3, 'Pathologist',            'Forensic Pathologist — Performs postmortem autopsies & histology tests'),
(4, 'Nurse',                  'Clinical Nurse — Manages patient check-in and updates exam findings'),
(5, 'EvidenceOfficer',        'Evidence Officer — Collects, stores, and logs chain of custody'),
(6, 'LabTechnician',          'Laboratory Technician — Conducts lab analyses and uploads test results'),
(7, 'Clerk',                  'Department Clerk — Registers patients, drafts MLEF, prepares court documents');

-- ============================================================
-- 2. GRANULAR PERMISSIONS (41 Individual Actions)
-- ============================================================
INSERT INTO Permission (PermissionID, PermissionCode, Module, Description) VALUES
-- Patients
(1,  'patient.create',      'Patients',     'Register new patient'),
(2,  'patient.read',        'Patients',     'View patient demographics'),
(3,  'patient.update',      'Patients',     'Update patient details'),
(4,  'patient.delete',      'Patients',     'Remove patient record'),
-- Clinical Cases
(5,  'case.create',         'ClinicalCases','Register new clinical case'),
(6,  'case.read',           'ClinicalCases','View clinical case details'),
(7,  'case.update',         'ClinicalCases','Update case status & information'),
(8,  'case.delete',         'ClinicalCases','Delete clinical case'),
-- Examinations
(9,  'examination.create',  'Examinations', 'Conduct & record clinical examination'),
(10, 'examination.read',    'Examinations', 'View examination findings'),
(11, 'examination.update',  'Examinations', 'Update examination findings'),
(12, 'examination.delete',  'Examinations', 'Delete examination record'),
-- MLEF Records
(13, 'mlef.create',         'MLEF',         'Issue new MLEF report'),
(14, 'mlef.read',           'MLEF',         'View MLEF records'),
(15, 'mlef.update',         'MLEF',         'Update MLEF record'),
(16, 'mlef.delete',         'MLEF',         'Delete MLEF record'),
-- Laboratory
(17, 'laboratory.create',   'Laboratory',   'Order laboratory test'),
(18, 'laboratory.read',     'Laboratory',   'View laboratory test results'),
(19, 'laboratory.update',   'Laboratory',   'Enter lab test results'),
(20, 'laboratory.delete',   'Laboratory',   'Cancel/Delete lab test'),
-- Evidence
(21, 'evidence.create',     'Evidence',     'Log new evidence item'),
(22, 'evidence.read',       'Evidence',     'View evidence items'),
(23, 'evidence.update',     'Evidence',     'Update evidence storage details'),
(24, 'evidence.delete',     'Evidence',     'Delete evidence item'),
(25, 'evidence.custody',    'Evidence',     'Log chain of custody transfer'),
-- Postmortem
(26, 'postmortem.create',   'Postmortem',   'Schedule & conduct autopsy'),
(27, 'postmortem.read',     'Postmortem',   'View postmortem case & autopsy report'),
(28, 'postmortem.update',   'Postmortem',   'Update autopsy findings & cause of death'),
(29, 'postmortem.delete',   'Postmortem',   'Delete postmortem record'),
-- Court Reports
(30, 'report.create',       'Reports',      'Draft medico-legal court report'),
(31, 'report.read',         'Reports',      'View court reports'),
(32, 'report.update',       'Reports',      'Edit court report draft'),
(33, 'report.delete',       'Reports',      'Delete court report'),
(34, 'report.dispatch',     'Reports',      'Dispatch report to High Court'),
-- Staff Management
(35, 'staff.create',        'Staff',        'Register new staff member'),
(36, 'staff.read',          'Staff',        'View staff directory & workloads'),
(37, 'staff.update',        'Staff',        'Edit staff profile & role'),
(38, 'staff.delete',        'Staff',        'Deactivate staff account'),
-- Audit & System
(39, 'audit.read',          'Audit',        'View system security audit logs'),
(40, 'audit.export',        'Audit',        'Export security audit trail'),
(41, 'backup.manage',       'System',       'Perform database backup & restore');

-- ============================================================
-- 3. ROLE PERMISSIONS MAPPING
-- ============================================================
-- Role 1: Admin (System Admin — Staff, Audit, Backups, Read-Only for Medical)
INSERT INTO RolePermission (RoleID, PermissionID) VALUES
(1,2),(1,6),(1,10),(1,14),(1,18),(1,22),(1,27),(1,31),(1,35),(1,36),(1,37),(1,38),(1,39),(1,40),(1,41);

-- Role 2: JMO (Judicial Medical Officer — Full Clinical, MLEF, Court Reports)
INSERT INTO RolePermission (RoleID, PermissionID) VALUES
(2,1),(2,2),(2,3),(2,4),(2,5),(2,6),(2,7),(2,8),(2,9),(2,10),(2,11),(2,12),(2,13),(2,14),(2,15),(2,16),(2,18),(2,22),(2,27),(2,30),(2,31),(2,32),(2,34),(2,36),(2,39);

-- Role 3: Pathologist (Postmortem, Lab Tests, Histology)
INSERT INTO RolePermission (RoleID, PermissionID) VALUES
(3,2),(3,6),(3,10),(3,14),(3,17),(3,18),(3,19),(3,20),(3,22),(3,26),(3,27),(3,28),(3,29),(3,31),(3,36);

-- Role 4: Nurse (Patient Check-in, Update Examination findings)
INSERT INTO RolePermission (RoleID, PermissionID) VALUES
(4,2),(4,3),(4,6),(4,10),(4,11),(4,14),(4,18),(4,36);

-- Role 5: Evidence Officer (Evidence Logging, Chain of Custody)
INSERT INTO RolePermission (RoleID, PermissionID) VALUES
(5,6),(5,18),(5,21),(5,22),(5,23),(5,24),(5,25),(5,36);

-- Role 6: Lab Technician (Laboratory Tests Execution & Results)
INSERT INTO RolePermission (RoleID, PermissionID) VALUES
(6,6),(6,17),(6,18),(6,19),(6,22),(6,27),(6,36);

-- Role 7: Clerk (Patient Registration, Case Entry, Draft MLEF & Reports)
INSERT INTO RolePermission (RoleID, PermissionID) VALUES
(7,1),(7,2),(7,3),(7,5),(7,6),(7,7),(7,13),(7,14),(7,15),(7,30),(7,31),(7,32),(7,36);

-- ============================================================
-- 4. STAFF (10 Members)
-- ============================================================
INSERT INTO Staff (StaffID, FullName, Role, SLMCRegNo, ContactNo, Email, Department) VALUES
(1, 'Dr. Kamal Perera',       'Pathologist',             'SLMC12345', '0771234567', 'kamal@forensys.com',    'Forensic Medicine'),
(2, 'Dr. Nimal Silva',        'JudicialMedicalOfficer', 'SLMC67890', '0719876543', 'nimal@forensys.com',    'Forensic Medicine'),
(3, 'Dr. Priya Jayasuriya',   'JudicialMedicalOfficer', 'SLMC11001', '0771110001', 'priya@forensys.com',    'Forensic Medicine'),
(4, 'Dr. Ravi Wickramasinghe','Pathologist',             'SLMC11002', '0771110002', 'ravi@forensys.com',     'Forensic Medicine'),
(5, 'Nurse Kamala Fernando',  'Nurse',                   NULL,        '0771110003', 'kamala@forensys.com',   'Forensic Medicine'),
(6, 'Mr. Sanath Perera',      'EvidenceOfficer',         NULL,        '0771110004', 'sanath@forensys.com',   'Forensic Medicine'),
(7, 'Dr. Manel Dissanayake',  'JudicialMedicalOfficer', 'SLMC11005', '0771110005', 'manel@forensys.com',    'Forensic Medicine'),
(8, 'Ms. Dilani Rathnayake',  'Clerk',                   NULL,        '0771110006', 'dilani@forensys.com',   'Administration'),
(9, 'Dr. Suneth Amarasena',   'Pathologist',             'SLMC11007', '0771110007', 'suneth@forensys.com',   'Forensic Medicine'),
(10,'Mr. Roshan Bandara',     'LabTechnician',           NULL,        '0771110008', 'roshan@forensys.com',   'Laboratory');

-- ============================================================
-- 5. USERS (Demo accounts, password: Password123)
-- SHA-256 of 'Password123' is '008c70392e3abfbd0fa47bbc2ed96aa99bd49e159727fcba0f2e6abeb3a9d601'
-- ============================================================
INSERT INTO User (UserID, Username, PasswordHash, UserRole, RoleID, StaffID) VALUES
(1, 'admin',    '008c70392e3abfbd0fa47bbc2ed96aa99bd49e159727fcba0f2e6abeb3a9d601', 'Admin',                  1, 1),
(2, 'dr_nimal', '008c70392e3abfbd0fa47bbc2ed96aa99bd49e159727fcba0f2e6abeb3a9d601', 'JudicialMedicalOfficer', 2, 2),
(3, 'dr_priya', '008c70392e3abfbd0fa47bbc2ed96aa99bd49e159727fcba0f2e6abeb3a9d601', 'JudicialMedicalOfficer', 2, 3),
(4, 'dr_ravi',  '008c70392e3abfbd0fa47bbc2ed96aa99bd49e159727fcba0f2e6abeb3a9d601', 'Pathologist',           3, 4),
(5, 'kamala',   '008c70392e3abfbd0fa47bbc2ed96aa99bd49e159727fcba0f2e6abeb3a9d601', 'Nurse',                 4, 5),
(6, 'sanath',   '008c70392e3abfbd0fa47bbc2ed96aa99bd49e159727fcba0f2e6abeb3a9d601', 'EvidenceOfficer',       5, 6),
(7, 'roshan',   '008c70392e3abfbd0fa47bbc2ed96aa99bd49e159727fcba0f2e6abeb3a9d601', 'LabTechnician',         6, 10),
(8, 'dilani',   '008c70392e3abfbd0fa47bbc2ed96aa99bd49e159727fcba0f2e6abeb3a9d601', 'Clerk',                 7, 8);

-- ============================================================
-- 6. PATIENTS (10 Patients)
-- ============================================================
INSERT INTO Patient (PatientID, FullName, NIC, DOB, Gender, Address, ContactNo, BHTNo, PersonStatus, NextOfKinName, NextOfKinContact) VALUES
(1,  'John Fernando',          '199912345678', '1999-05-10', 'Male',   '56, Galle Road, Colombo 3',        '0771234567', 'BHT-1000', 'Alive',    'Mary Fernando',      '0771234568'),
(2,  'Samarawickrama Kumara',  '197203145678', '1972-03-14', 'Male',   '12, Kandy Road, Peradeniya',      '0712223334', 'BHT-1001', 'Alive',    'Sita Kumara',        '0712223335'),
(3,  'Dilrukshi Perera',       '198507246789', '1985-07-24', 'Female', '45, Temple Road, Kandy',           '0723334445', 'BHT-1002', 'Alive',    'Rohan Perera',       '0723334446'),
(4,  'Mohamed Ismail',         '200104078901', '2001-04-07', 'Male',   '7, Main Street, Batticaloa',       '0768887776', 'BHT-1003', 'Alive',    'Fathima Ismail',     '0768887777'),
(5,  'Nadeeka Senanayake',     '199211159012', '1992-11-15', 'Female', '89, Peradeniya Road, Kandy',       '0754445556', 'BHT-1004', 'Alive',    'Chaminda Senanayake','0754445557'),
(6,  'Ruwan Chandrasekara',    '196806202345', '1968-06-20', 'Male',   '23, High Level Road, Nugegoda',    '0717778889', 'BHT-1005', 'Deceased', 'Kamani Chandrasekara','0717778890'),
(7,  'Anusha Wickramasinghe',  '199308309876', '1993-08-30', 'Female', '56, Baseline Road, Colombo 8',    '0741112223', 'BHT-1006', 'Alive',    'Nimal Wickramasinghe','0741112224'),
(8,  'Pradeep Rathnasiri',     '197912114567', '1979-12-11', 'Male',   '34, Station Road, Matara',        '0762223334', 'BHT-1007', 'Alive',    'Anoma Rathnasiri',   '0762223335'),
(9,  'Lakshmi Subramaniam',    '200206135678', '2002-06-13', 'Female', '12, Kandy Road, Jaffna',           '0758889990', 'BHT-1008', 'Alive',    'Subramaniam Kumar',  '0758889991'),
(10, 'Chamara Dissanayake',    '198801287890', '1988-01-28', 'Male',   '78, Colombo Road, Kurunegala',    '0779990001', 'BHT-1009', 'Deceased', 'Nilmini Dissanayake','0779990002');

-- ============================================================
-- 7. CLINICAL CASES (8 Cases assigned across ALL 4 Doctors)
-- ============================================================
INSERT INTO ClinicalCase (CaseID, ReferenceNo, ReferralSource, IncidentDate, IncidentLocation, Description, PoliceStation, PoliceReferenceNo, CourtReferenceNo, Status, PatientID, CaseTypeID, StaffID) VALUES
(1, 'FMD/CC/2026/001', 'Colombo National Hospital', '2026-01-15 14:30:00', 'Colombo 3',   'Assault injuries — lacerations on forehead and facial trauma',              'Fort Police Station',       'PS/COL/2026/1123', 'CR/CMB/2026/045',  'Closed',          1, 3, 1),
(2, 'FMD/CC/2026/002', 'Kandy Teaching Hospital',   '2026-02-20 09:00:00', 'Kandy',        'Road traffic accident — fracture of right femur and head concussion',      'Kandy Police Station',      'PS/KDY/2026/0234', NULL,               'PendingCourt',    2, 2, 2),
(3, 'FMD/CC/2026/003', 'Police Referral',           '2026-03-05 16:00:00', 'Batticaloa',   'Alleged sexual assault examination requested by court order',              'Batticaloa Police Station', 'PS/BTC/2026/0089', 'CR/BTC/2026/011',  'UnderExamination',3, 4, 3),
(4, 'FMD/CC/2026/004', 'Colombo National Hospital', '2026-03-18 11:15:00', 'Nugegoda',     'Suspected organophosphate chemical poisoning and toxicity',               'Nugegoda Police Station',   'PS/NGG/2026/0567', NULL,               'Open',            4, 5, 4),
(5, 'FMD/CC/2026/005', 'Colombo South Hospital',    '2026-04-10 08:00:00', 'Colombo 8',    'Stab wounds on chest — penetrating sharp object injury',                   'Wellawatta Police Station', 'PS/WLW/2026/0891', 'CR/CMB/2026/102',  'PendingCourt',    5, 3, 1),
(6, 'FMD/CC/2026/006', 'Matara General Hospital',   '2026-05-12 10:00:00', 'Matara',       'Workplace machinery accident — crush injury to upper limb',                'Matara Police Station',     'PS/MAT/2026/0112', NULL,               'UnderExamination',7, 2, 2),
(7, 'FMD/CC/2026/007', 'Jaffna Teaching Hospital',  '2026-06-01 15:30:00', 'Jaffna',       'Physical assault with blunt weapon — multiple contusions',                 'Jaffna Police Station',     'PS/JFN/2026/0455', 'CR/JFN/2026/088',  'Open',            8, 3, 3),
(8, 'FMD/CC/2026/008', 'Kurunegala Hospital',       '2026-06-20 13:00:00', 'Kurunegala',   'Acute alcohol and substance overdose toxicity evaluation',                 'Kurunegala Police Station', 'PS/KGL/2026/0334', NULL,               'Open',            9, 5, 4);

-- ============================================================
-- 8. EXAMINATIONS (6 Records)
-- ============================================================
INSERT INTO Examination (ExaminationID, CaseID, StaffID, ExaminationDate, ExaminationType, Findings) VALUES
(1, 1, 1, '2026-01-16 10:00:00', 'Clinical',        'Three lacerations on scalp (3cm, 2cm). Contusions on forearm.'),
(2, 2, 2, '2026-02-21 09:30:00', 'Clinical',        'Closed fracture of right femur confirmed on X-ray. Head laceration 5cm.'),
(3, 3, 3, '2026-03-06 10:00:00', 'SexualAssault',   'SAEK procedure completed. Vaginal & clothing swabs collected for DNA.'),
(4, 4, 4, '2026-03-19 09:00:00', 'ToxicologyEvaluation', 'Miosis, hypersalivation, and respiratory distress consistent with cholinesterase inhibition.'),
(5, 5, 1, '2026-04-11 08:30:00', 'Clinical',        'Two penetrating stab wounds on right chest (4cm depth). Haemothorax detected.'),
(6, 6, 2, '2026-05-13 11:00:00', 'AccidentInjury',   'Crush injury right hand with compound metacarpal fractures.');

-- ============================================================
-- 9. MLEF RECORDS (5 Records)
-- ============================================================
INSERT INTO MLEFRecord (MLEFRecordID, CaseID, ExaminationID, MLEFNumber, IssuedDate, IssuedBy, NatureOfHarm, CategoryOfHurt, GreviousInjury, CausativeWeapon, AlcoholTest, DrugTest) VALUES
(1, 1, 1, 'MLEF/2026/001', '2026-01-17', 1, 'Blunt force trauma causing scalp lacerations',        'Hurt',          NULL,                      'Blunt Object', 'Negative', 'Negative'),
(2, 2, 2, 'MLEF/2026/002', '2026-02-22', 2, 'Fracture of right femur & forehead laceration',         'Grievous Hurt', 'Fractured Femur',         'Motor Vehicle', 'Negative', 'Negative'),
(3, 3, 3, 'MLEF/2026/003', '2026-03-07', 3, 'Sexual assault protocol findings documented',           'Grievous Hurt', 'Psychological Trauma',    'Physical Force','Negative', 'Negative'),
(4, 4, 4, 'MLEF/2026/004', '2026-03-20', 4, 'Chemical toxicity following poison ingestion',          'Grievous Hurt', 'Organ failure risk',      'Pesticide',    'Negative', 'Positive'),
(5, 5, 5, 'MLEF/2026/005', '2026-04-12', 1, 'Penetrating stab wounds causing haemothorax',           'Grievous Hurt', 'Penetrating Chest Injury','Knife',        'Negative', 'Negative');

-- ============================================================
-- 10. REFERRALS (5 Records)
-- ============================================================
INSERT INTO Referral (ReferralID, CaseID, Department, ReferralDate, Reason, ReportReceived) VALUES
(1, 2, 'Orthopaedics',          '2026-02-21', 'Confirm right femur fracture surgical alignment', TRUE),
(2, 3, 'Gynaecology',           '2026-03-06', 'Detailed gynaecological evaluation and STI screen', TRUE),
(3, 4, 'Clinical Toxicology',   '2026-03-19', 'Cholinesterase level monitoring & antidote management', FALSE),
(4, 5, 'Cardiothoracic Surgery','2026-04-11', 'Intercostal tube drain placement for haemothorax', TRUE),
(5, 6, 'Plastic & Hand Surgery', '2026-05-13', 'Reconstructive hand surgery evaluation', FALSE);

-- ============================================================
-- 11. REVIEWS (5 Records)
-- ============================================================
INSERT INTO Review (ReviewID, CaseID, ReviewType, ReviewDate, ReviewedBy, Findings) VALUES
(1, 1, 'Internal',     '2026-01-25', 'Dr. Kamal Perera',      'Review completed. Injuries accurately documented.'),
(2, 2, 'Medico-Legal', '2026-03-01', 'Dr. Nimal Silva',        'Report verified for court submission.'),
(3, 3, 'Internal',     '2026-03-15', 'Dr. Priya Jayasuriya',   'SAEK chain of custody verified and sealed.'),
(4, 4, 'Departmental', '2026-03-25', 'Dr. Ravi Wickramasinghe', 'Toxicology report pending GA confirmation.'),
(5, 5, 'Medico-Legal', '2026-04-20', 'Dr. Kamal Perera',      'Stab injury report finalized for High Court.');

-- ============================================================
-- 12. LABORATORY TESTS (6 Records)
-- ============================================================
INSERT INTO LaboratoryTest (TestID, CaseID, TestType, SampleType, DateRequested, Laboratory, Result, DateReceived) VALUES
(1, 1, 'Blood Alcohol',    'Blood',  '2026-01-16', 'Government Analyst Lab', 'Ethanol: 0 mg/100ml — Negative', '2026-01-20'),
(2, 3, 'DNA Profiling',    'Swab',   '2026-03-06', 'Forensic Biology Lab',   'DNA profile extracted — matches suspect exhibit', '2026-03-25'),
(3, 4, 'Toxicology Panel', 'Blood',  '2026-03-19', 'Government Analyst Lab', NULL, NULL),
(4, 5, 'Blood Grouping',   'Blood',  '2026-04-11', 'Government Analyst Lab', 'Blood Group: O Positive', '2026-04-15'),
(5, 7, 'Histopathology',   'Tissue', '2026-06-02', 'General Hospital Lab',   NULL, NULL),
(6, 8, 'Drug Screen',      'Urine',  '2026-06-21', 'Government Analyst Lab', NULL, NULL);

-- ============================================================
-- 13. MEDICO-LEGAL REPORTS (5 Records)
-- ============================================================
INSERT INTO MedicoLegalReport (ReportID, CaseID, StaffID, CourtName, SerialNo, DateIssued, DateDispatched, TrialDate, Status) VALUES
(1, 1, 1, 'Colombo Magistrate Court', 'MLR/CMB/2026/001', '2026-01-25', '2026-01-27', '2026-03-10', 'Dispatched'),
(2, 2, 2, 'Kandy High Court',         'MLR/KDY/2026/001', '2026-03-01', '2026-03-05', '2026-05-15', 'Dispatched'),
(3, 3, 3, 'Batticaloa High Court',    'MLR/BTC/2026/001', '2026-03-20', NULL,          '2026-06-10', 'Issued'),
(4, 5, 1, 'Colombo High Court',       'MLR/CMB/2026/002', '2026-04-20', NULL,          '2026-07-20', 'Draft'),
(5, 7, 3, 'Jaffna Magistrate Court',  'MLR/JFN/2026/001', '2026-06-10', NULL,          '2026-08-15', 'Draft');

-- ============================================================
-- 14. COURT DOCUMENTS (5 Records)
-- ============================================================
INSERT INTO CourtDocument (DocID, CaseID, DocType, CourtName, TrialDate, DateReceived) VALUES
(1, 1, 'B Report',      'Colombo Magistrate Court', '2026-03-10', '2026-01-10'),
(2, 2, 'Summons',       'Kandy High Court',          '2026-05-15', '2026-02-28'),
(3, 3, 'Court Order',   'Batticaloa High Court',     '2026-06-10', '2026-03-04'),
(4, 5, 'Indictment',    'Colombo High Court',        '2026-07-20', '2026-04-05'),
(5, 7, 'Summons',       'Jaffna Magistrate Court',   '2026-08-15', '2026-06-05');

-- ============================================================
-- 15. EVIDENCE (5 Records)
-- ============================================================
INSERT INTO Evidence (EvidenceID, CaseID, EvidenceType, Description, DateCollected, CollectedBy, StorageLocation, Status) VALUES
(1, 1, 'Clothing',   'Torn shirt with bloodstains from victim',                  '2026-01-15', 6, 'Evidence Room A — Locker 3',  'InStorage'),
(2, 3, 'Biological', 'SAEK swab kit — sealed per legal protocol',                 '2026-03-06', 6, 'Cold Storage Unit B',         'InCourt'),
(3, 4, 'Biological', 'Gastric lavage sample & blood vials',                      '2026-03-18', 6, 'Cold Storage Unit A',         'InStorage'),
(4, 5, 'Weapon',     'Kitchen knife (20cm blade) with blood residues',            '2026-04-10', 6, 'Evidence Room A — Locker 7',  'InCourt'),
(5, 7, 'Clothing',   'Victim jacket with tear marks',                            '2026-06-01', 6, 'Evidence Room B — Locker 2',  'InStorage');

-- ============================================================
-- 16. CHAIN OF CUSTODY (5 Records)
-- ============================================================
INSERT INTO ChainOfCustody (CustodyID, EvidenceID, TransferDateTime, TransferredBy, TransferredTo, Purpose, Remarks) VALUES
(1, 1, '2026-01-16 09:00:00', 'Mr. Sanath Perera',     'Government Analyst Lab',       'Lab analysis — blood alcohol', 'Sealed evidence bag'),
(2, 2, '2026-03-07 10:00:00', 'Mr. Sanath Perera',     'Forensic Biology Lab',          'DNA profiling',                'Cold chain maintained'),
(3, 2, '2026-03-24 14:00:00', 'Forensic Biology Lab',   'Batticaloa High Court',        'court exhibit submission',     'Court order ref CR/BTC/2026/011'),
(4, 3, '2026-03-19 08:30:00', 'Mr. Sanath Perera',     'Government Analyst Lab',       'Toxicology screen',            'Sealed sample vial'),
(5, 4, '2026-04-25 09:15:00', 'Mr. Sanath Perera',     'Colombo High Court Registry',  'court exhibit submission',     'Exhibit tag attached');

-- ============================================================
-- 17. POSTMORTEM CASES (5 Cases assigned to Pathologists)
-- ============================================================
INSERT INTO PostmortemCase (PMCaseID, PatientID, StaffID, InquestNo, DateOfInquest, InquirerName, PlaceOfPM, PoliceStation, PoliceReferenceNo, CourtReferenceNo, OfficerContact, TypeOfDeath, Status) VALUES
(1, 6,  1, 'INQ/2026/001', '2026-04-05', 'Magistrate Jayaratne', 'Colombo Mortuary',    'Nugegoda Police Station',   'PS/NGG/2026/0445', 'CR/CMB/2026/088', '0112345678', 'Homicide',  'Completed'),
(2, 10, 4, 'INQ/2026/002', '2026-05-10', 'Magistrate Silva',     'Kurunegala Mortuary', 'Kurunegala Police Station', 'PS/KGL/2026/0901', 'CR/KGL/2026/044', '0372345678', 'Unnatural', 'Completed'),
(3, 6,  1, 'INQ/2026/003', '2026-06-01', 'Magistrate Perera',    'Colombo Mortuary',    'Fort Police Station',       'PS/COL/2026/0789', NULL,               '0771234567', 'Accidental','Scheduled'),
(4, 10, 4, 'INQ/2026/004', '2026-06-15', 'Magistrate Fernando',  'Kandy Mortuary',      'Kandy Police Station',      'PS/KDY/2026/0889', 'CR/KDY/2026/012', '0812345678', 'Suicide',   'Scheduled'),
(5, 6,  9, 'INQ/2026/005', '2026-07-02', 'Magistrate Wickram',   'Matara Mortuary',     'Matara Police Station',     'PS/MAT/2026/0556', NULL,               '0412345678', 'Natural',   'Scheduled');

-- ============================================================
-- 18. PM RECORDS (5 Autopsy Records)
-- ============================================================
INSERT INTO PMRecord (PMRecordID, PMCaseID, StaffID, ExternalFindings, InternalFindings, CauseOfDeath_Ia, CauseOfDeath_Ib, CauseOfDeath_Ic, CauseOfDeath_II, MannerOfDeath, Verdict, ReportDate, Status) VALUES
(1, 1, 1, 'Multiple stab wounds on chest (3 wounds, 3-5cm). Defence injuries on arms.', 'Haemothorax 800ml right side. Laceration of right lung lobe.', 'Haemothorax', 'Multiple stab wounds to chest', 'Assault with sharp object', 'None', 'Homicide', 'Homicide', '2026-04-15', 'Finalized'),
(2, 2, 4, 'Cyanosis of nail beds, petechial haemorrhages on conjunctivae.', 'Pulmonary oedema, cerebral congestion, gastric contents smell of pesticide.', 'Asphyxia & Pulmonary Oedema', 'Organophosphate Poisoning', 'Ingestion of pesticide', 'None', 'Suicide', 'Suicide', '2026-05-20', 'Finalized'),
(3, 3, 1, 'Multiple abrasion marks on body, skull fracture on occipital region.', 'Extradural haematoma (150ml). Laceration of brain tissue.', 'Extradural Haematoma', 'Blunt head trauma', 'Fall from height', 'None', 'Accidental', 'Accidental', '2026-06-05', 'Draft'),
(4, 4, 4, 'Ligature mark around neck above thyroid cartilage, non-continuous.', 'Subcutaneous bruising corresponding to ligature. Asphyxial signs present.', 'Asphyxia', 'Hanging', 'Self-suspension', 'None', 'Suicide', 'Suicide', '2026-06-18', 'Draft'),
(5, 5, 9, 'No external signs of violence. Mild peripheral oedema.', 'Severe coronary atherosclerosis (90% stenosis LAD). Cardiomegaly 520g.', 'Acute Myocardial Infarction', 'Coronary Artery Atherosclerosis', 'Ischaemic Heart Disease', 'Hypertension', 'Natural', 'Natural Death', '2026-07-05', 'Draft');

-- ============================================================
-- 19. DOCUMENTS (5 Records)
-- ============================================================
INSERT INTO Document (DocumentID, CaseID, PMCaseID, DocumentType, FileName, FilePath, UploadedBy) VALUES
(1, 1,    NULL, 'PDF',         'MLEF_FMD_CC_2026_001.pdf',       '/docs/clinical/MLEF_001.pdf',        1),
(2, 2,    NULL, 'ScannedForm', 'XRay_Case2_Femur.jpg',            '/docs/clinical/XRay_Case2.jpg',       2),
(3, 3,    NULL, 'PDF',         'SAEK_Report_Case3.pdf',           '/docs/clinical/SAEK_Case3.pdf',       3),
(4, NULL, 1,    'PDF',         'PMReport_INQ_2026_001.pdf',       '/docs/postmortem/PMReport_001.pdf',   1),
(5, NULL, 2,    'Image',       'PMPhoto_INQ_2026_002_01.jpg',     '/docs/postmortem/PMPhoto_002.jpg',    4);

SET FOREIGN_KEY_CHECKS = 1;
