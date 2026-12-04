-- ============================================================
-- ForenSys_db
-- Forensic Medical Department Database Schema (Complete Updated Version with Granular RBAC)
-- 21 Tables, 8 Views, 8 Stored Procedures, 8 Triggers
-- ============================================================

CREATE DATABASE IF NOT EXISTS ForenSys_db;
USE ForenSys_db;

SET FOREIGN_KEY_CHECKS = 0;

-- DROP VIEWS IF EXIST
DROP VIEW IF EXISTS vw_MLEFHistory;
DROP VIEW IF EXISTS vw_StaffCaseWorkload;
DROP VIEW IF EXISTS vw_DailyCaseLog;
DROP VIEW IF EXISTS vw_PendingLabTests;
DROP VIEW IF EXISTS vw_PostmortemSummary;
DROP VIEW IF EXISTS vw_EvidenceCustodyTrail;
DROP VIEW IF EXISTS vw_PendingCourtReports;
DROP VIEW IF EXISTS vw_CaseSummary;

-- DROP TABLES IF EXIST
DROP TABLE IF EXISTS AuditLog;
DROP TABLE IF EXISTS Document;
DROP TABLE IF EXISTS PMRecord;
DROP TABLE IF EXISTS PostmortemCase;
DROP TABLE IF EXISTS ChainOfCustody;
DROP TABLE IF EXISTS Evidence;
DROP TABLE IF EXISTS CourtDocument;
DROP TABLE IF EXISTS MedicoLegalReport;
DROP TABLE IF EXISTS LaboratoryTest;
DROP TABLE IF EXISTS Review;
DROP TABLE IF EXISTS Referral;
DROP TABLE IF EXISTS MLEFRecord;
DROP TABLE IF EXISTS Examination;
DROP TABLE IF EXISTS ClinicalCase;
DROP TABLE IF EXISTS CaseType;
DROP TABLE IF EXISTS Patient;
DROP TABLE IF EXISTS User;
DROP TABLE IF EXISTS RolePermission;
DROP TABLE IF EXISTS Permission;
DROP TABLE IF EXISTS Role;
DROP TABLE IF EXISTS Staff;

-- ============================================================
-- 1. ROLE
-- ============================================================
CREATE TABLE Role (
    RoleID INT AUTO_INCREMENT PRIMARY KEY,
    RoleName VARCHAR(50) UNIQUE NOT NULL,
    Description VARCHAR(255)
);

-- ============================================================
-- 2. PERMISSION
-- ============================================================
CREATE TABLE Permission (
    PermissionID INT AUTO_INCREMENT PRIMARY KEY,
    PermissionCode VARCHAR(100) UNIQUE NOT NULL,
    Module VARCHAR(50) NOT NULL,
    Description VARCHAR(255)
);

-- ============================================================
-- 3. ROLE PERMISSION (Granular Junction Table)
-- ============================================================
CREATE TABLE RolePermission (
    RoleID INT NOT NULL,
    PermissionID INT NOT NULL,
    PRIMARY KEY (RoleID, PermissionID),
    FOREIGN KEY (RoleID) REFERENCES Role(RoleID) ON DELETE CASCADE,
    FOREIGN KEY (PermissionID) REFERENCES Permission(PermissionID) ON DELETE CASCADE
);

-- ============================================================
-- 4. STAFF
-- ============================================================
CREATE TABLE Staff (
    StaffID INT AUTO_INCREMENT PRIMARY KEY,
    FullName VARCHAR(100) NOT NULL,
    Role VARCHAR(50) NOT NULL,
    SLMCRegNo VARCHAR(50),
    ContactNo VARCHAR(20),
    Email VARCHAR(100) UNIQUE,
    Department VARCHAR(100),
    IsActive BOOLEAN DEFAULT TRUE,
    CreatedAt DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- 5. USER
-- ============================================================
CREATE TABLE User (
    UserID INT AUTO_INCREMENT PRIMARY KEY,
    Username VARCHAR(50) UNIQUE NOT NULL,
    PasswordHash VARCHAR(255) NOT NULL,
    UserRole VARCHAR(50) NOT NULL,
    RoleID INT,
    LastLogin DATETIME,
    IsActive BOOLEAN DEFAULT TRUE,
    StaffID INT UNIQUE,
    FOREIGN KEY (RoleID) REFERENCES Role(RoleID) ON DELETE SET NULL,
    FOREIGN KEY (StaffID) REFERENCES Staff(StaffID) ON DELETE SET NULL
);

-- ============================================================
-- 6. PATIENT
-- ============================================================
CREATE TABLE Patient (
    PatientID INT AUTO_INCREMENT PRIMARY KEY,
    FullName VARCHAR(100) NOT NULL,
    NIC VARCHAR(20) UNIQUE,
    DOB DATE,
    Age INT,
    Gender VARCHAR(20),
    Address TEXT,
    ContactNo VARCHAR(20),
    BHTNo VARCHAR(50),
    PersonStatus VARCHAR(20) DEFAULT 'Alive',
    NextOfKinName VARCHAR(100),
    NextOfKinContact VARCHAR(20),
    CreatedAt DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- 7. CASE TYPE
-- ============================================================
CREATE TABLE CaseType (
    CaseTypeID INT AUTO_INCREMENT PRIMARY KEY,
    CaseTypeName VARCHAR(50) UNIQUE NOT NULL,
    Description VARCHAR(255)
);

-- ============================================================
-- 8. CLINICAL CASE
-- ============================================================
CREATE TABLE ClinicalCase (
    CaseID INT AUTO_INCREMENT PRIMARY KEY,
    ReferenceNo VARCHAR(50) UNIQUE NOT NULL,
    PatientID INT NOT NULL,
    CaseTypeID INT NOT NULL,
    StaffID INT NOT NULL,
    MLEFNo VARCHAR(50),
    ReferralSource VARCHAR(100),
    IncidentDate DATETIME,
    IncidentLocation VARCHAR(200),
    Description TEXT,
    PoliceStation VARCHAR(100),
    PoliceReferenceNo VARCHAR(50),
    CourtReferenceNo VARCHAR(50),
    ExaminationDate DATETIME,
    Status VARCHAR(50) DEFAULT 'Open',
    CreatedAt DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (PatientID) REFERENCES Patient(PatientID) ON DELETE RESTRICT,
    FOREIGN KEY (CaseTypeID) REFERENCES CaseType(CaseTypeID) ON DELETE RESTRICT,
    FOREIGN KEY (StaffID) REFERENCES Staff(StaffID) ON DELETE RESTRICT,
    CONSTRAINT chk_case_status CHECK (Status IN ('Open', 'UnderExamination', 'PendingCourt', 'Closed'))
);

-- ============================================================
-- 9. EXAMINATION
-- ============================================================
CREATE TABLE Examination (
    ExaminationID INT AUTO_INCREMENT PRIMARY KEY,
    CaseID INT NOT NULL,
    StaffID INT NOT NULL,
    ExaminationDate DATETIME DEFAULT CURRENT_TIMESTAMP,
    ExaminationType VARCHAR(100),
    Findings TEXT,
    FOREIGN KEY (CaseID) REFERENCES ClinicalCase(CaseID) ON DELETE CASCADE,
    FOREIGN KEY (StaffID) REFERENCES Staff(StaffID) ON DELETE RESTRICT
);

-- ============================================================
-- 10. MLEF RECORD
-- ============================================================
CREATE TABLE MLEFRecord (
    MLEFRecordID INT AUTO_INCREMENT PRIMARY KEY,
    CaseID INT NOT NULL,
    ExaminationID INT,
    MLEFNumber VARCHAR(50) UNIQUE NOT NULL,
    IssuedDate DATE DEFAULT (CURRENT_DATE),
    IssuedBy INT NOT NULL,
    NatureOfHarm TEXT,
    CategoryOfHurt VARCHAR(50),
    GreviousInjury VARCHAR(100),
    CausativeWeapon VARCHAR(100),
    AlcoholTest VARCHAR(100),
    DrugTest VARCHAR(100),
    SexualAssaultFindings TEXT,
    FOREIGN KEY (CaseID) REFERENCES ClinicalCase(CaseID) ON DELETE CASCADE,
    FOREIGN KEY (ExaminationID) REFERENCES Examination(ExaminationID) ON DELETE SET NULL,
    FOREIGN KEY (IssuedBy) REFERENCES Staff(StaffID) ON DELETE RESTRICT
);

-- ============================================================
-- 11. REFERRAL
-- ============================================================
CREATE TABLE Referral (
    ReferralID INT AUTO_INCREMENT PRIMARY KEY,
    CaseID INT NOT NULL,
    Department VARCHAR(100) NOT NULL,
    ReferralDate DATE DEFAULT (CURRENT_DATE),
    Reason TEXT,
    ReportReceived BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (CaseID) REFERENCES ClinicalCase(CaseID) ON DELETE CASCADE
);

-- ============================================================
-- 12. REVIEW
-- ============================================================
CREATE TABLE Review (
    ReviewID INT AUTO_INCREMENT PRIMARY KEY,
    CaseID INT NOT NULL,
    ReviewType VARCHAR(50),
    ReviewDate DATE DEFAULT (CURRENT_DATE),
    ReviewedBy VARCHAR(100),
    Findings TEXT,
    FOREIGN KEY (CaseID) REFERENCES ClinicalCase(CaseID) ON DELETE CASCADE
);

-- ============================================================
-- 13. LABORATORY TEST
-- ============================================================
CREATE TABLE LaboratoryTest (
    TestID INT AUTO_INCREMENT PRIMARY KEY,
    CaseID INT NOT NULL,
    TestType VARCHAR(100) NOT NULL,
    SampleType VARCHAR(100),
    DateRequested DATE DEFAULT (CURRENT_DATE),
    Laboratory VARCHAR(100),
    Result TEXT,
    DateReceived DATE,
    FOREIGN KEY (CaseID) REFERENCES ClinicalCase(CaseID) ON DELETE CASCADE
);

-- ============================================================
-- 14. MEDICO-LEGAL REPORT
-- ============================================================
CREATE TABLE MedicoLegalReport (
    ReportID INT AUTO_INCREMENT PRIMARY KEY,
    CaseID INT NOT NULL,
    StaffID INT NOT NULL,
    CourtName VARCHAR(100) NOT NULL,
    SerialNo VARCHAR(50) UNIQUE,
    DateIssued DATE,
    DateDispatched DATE,
    TrialDate DATE,
    Status VARCHAR(50) DEFAULT 'Draft',
    FOREIGN KEY (CaseID) REFERENCES ClinicalCase(CaseID) ON DELETE CASCADE,
    FOREIGN KEY (StaffID) REFERENCES Staff(StaffID) ON DELETE RESTRICT,
    CONSTRAINT chk_mlr_status CHECK (Status IN ('Draft', 'Issued', 'Dispatched'))
);

-- ============================================================
-- 15. COURT DOCUMENT
-- ============================================================
CREATE TABLE CourtDocument (
    DocID INT AUTO_INCREMENT PRIMARY KEY,
    CaseID INT NOT NULL,
    DocType VARCHAR(50) NOT NULL,
    CourtName VARCHAR(100),
    TrialDate DATE,
    DateReceived DATE DEFAULT (CURRENT_DATE),
    FOREIGN KEY (CaseID) REFERENCES ClinicalCase(CaseID) ON DELETE CASCADE
);

-- ============================================================
-- 16. EVIDENCE
-- ============================================================
CREATE TABLE Evidence (
    EvidenceID INT AUTO_INCREMENT PRIMARY KEY,
    CaseID INT NOT NULL,
    EvidenceType VARCHAR(100) NOT NULL,
    Description TEXT,
    DateCollected DATE DEFAULT (CURRENT_DATE),
    CollectedBy INT NOT NULL,
    StorageLocation VARCHAR(100),
    Status VARCHAR(50) DEFAULT 'InStorage',
    FOREIGN KEY (CaseID) REFERENCES ClinicalCase(CaseID) ON DELETE RESTRICT,
    FOREIGN KEY (CollectedBy) REFERENCES Staff(StaffID) ON DELETE RESTRICT,
    CONSTRAINT chk_evidence_status CHECK (Status IN ('InStorage', 'InTransit', 'InCourt', 'Released'))
);

-- ============================================================
-- 17. CHAIN OF CUSTODY
-- ============================================================
CREATE TABLE ChainOfCustody (
    CustodyID INT AUTO_INCREMENT PRIMARY KEY,
    EvidenceID INT NOT NULL,
    TransferDateTime DATETIME DEFAULT CURRENT_TIMESTAMP,
    TransferredBy VARCHAR(100) NOT NULL,
    TransferredTo VARCHAR(100) NOT NULL,
    Purpose TEXT,
    Remarks TEXT,
    FOREIGN KEY (EvidenceID) REFERENCES Evidence(EvidenceID) ON DELETE RESTRICT
);

-- ============================================================
-- 18. POSTMORTEM CASE
-- ============================================================
CREATE TABLE PostmortemCase (
    PMCaseID INT AUTO_INCREMENT PRIMARY KEY,
    PatientID INT NOT NULL,
    StaffID INT NOT NULL,
    InquestNo VARCHAR(50) UNIQUE NOT NULL,
    DateOfInquest DATE DEFAULT (CURRENT_DATE),
    InquirerName VARCHAR(100),
    PlaceOfPM VARCHAR(100),
    PoliceStation VARCHAR(100),
    PoliceReferenceNo VARCHAR(50),
    CourtReferenceNo VARCHAR(50),
    OfficerContact VARCHAR(20),
    TypeOfDeath VARCHAR(50),
    Status VARCHAR(50) DEFAULT 'Scheduled',
    FOREIGN KEY (PatientID) REFERENCES Patient(PatientID) ON DELETE RESTRICT,
    FOREIGN KEY (StaffID) REFERENCES Staff(StaffID) ON DELETE RESTRICT,
    CONSTRAINT chk_pm_status CHECK (Status IN ('Scheduled', 'InProgress', 'Completed', 'Cancelled'))
);

-- ============================================================
-- 19. PM RECORD
-- ============================================================
CREATE TABLE PMRecord (
    PMRecordID INT AUTO_INCREMENT PRIMARY KEY,
    PMCaseID INT UNIQUE NOT NULL,
    StaffID INT NOT NULL,
    ExternalFindings TEXT,
    InternalFindings TEXT,
    CauseOfDeath_Ia TEXT,
    CauseOfDeath_Ib TEXT,
    CauseOfDeath_Ic TEXT,
    CauseOfDeath_II TEXT,
    MannerOfDeath VARCHAR(50),
    Verdict VARCHAR(50),
    ReportDate DATE DEFAULT (CURRENT_DATE),
    Status VARCHAR(50) DEFAULT 'Draft',
    FOREIGN KEY (PMCaseID) REFERENCES PostmortemCase(PMCaseID) ON DELETE CASCADE,
    FOREIGN KEY (StaffID) REFERENCES Staff(StaffID) ON DELETE RESTRICT
);

-- ============================================================
-- 20. DOCUMENT
-- ============================================================
CREATE TABLE Document (
    DocumentID INT AUTO_INCREMENT PRIMARY KEY,
    CaseID INT,
    PMCaseID INT,
    DocumentType VARCHAR(50),
    FileName VARCHAR(150) NOT NULL,
    FilePath VARCHAR(255) NOT NULL,
    UploadedDate DATETIME DEFAULT CURRENT_TIMESTAMP,
    UploadedBy INT,
    FOREIGN KEY (CaseID) REFERENCES ClinicalCase(CaseID),
    FOREIGN KEY (PMCaseID) REFERENCES PostmortemCase(PMCaseID),
    FOREIGN KEY (UploadedBy) REFERENCES Staff(StaffID)
);

-- ============================================================
-- 21. AUDIT LOG
-- ============================================================
CREATE TABLE AuditLog (
    AuditID INT AUTO_INCREMENT PRIMARY KEY,
    UserID INT,
    Username VARCHAR(50),
    UserRole VARCHAR(50),
    ActionType VARCHAR(50) NOT NULL,
    Module VARCHAR(50),
    TableAffected VARCHAR(50),
    RecordID INT,
    ActionDateTime DATETIME DEFAULT CURRENT_TIMESTAMP,
    Details TEXT,
    IPAddress VARCHAR(50),
    FOREIGN KEY (UserID) REFERENCES User(UserID) ON DELETE SET NULL
);

-- ============================================================
-- INDEXES
-- ============================================================
CREATE INDEX idx_patient_nic ON Patient(NIC);
CREATE INDEX idx_case_reference ON ClinicalCase(ReferenceNo);
CREATE INDEX idx_case_patient ON ClinicalCase(PatientID);
CREATE INDEX idx_case_type ON ClinicalCase(CaseTypeID);
CREATE INDEX idx_examination_case ON Examination(CaseID);
CREATE INDEX idx_mlef_case ON MLEFRecord(CaseID);
CREATE INDEX idx_lab_case ON LaboratoryTest(CaseID);
CREATE INDEX idx_evidence_case ON Evidence(CaseID);
CREATE INDEX idx_pmcase_patient ON PostmortemCase(PatientID);
CREATE INDEX idx_document_case ON Document(CaseID);
CREATE INDEX idx_document_pmcase ON Document(PMCaseID);
CREATE INDEX idx_audit_module ON AuditLog(Module);

-- ============================================================
-- CASE TYPE SEED DATA
-- ============================================================
INSERT INTO CaseType (CaseTypeName, Description) VALUES
('Clinical', 'General clinical forensic examination'),
('Accident', 'Road traffic or workplace accident case'),
('Assault', 'Physical assault related case'),
('SexualAssault', 'Sexual assault examination case'),
('Toxicology', 'Poisoning or substance related case'),
('Homicide', 'Suspected homicide case'),
('Autopsy', 'Postmortem examination case');

-- ============================================================
-- VIEWS
-- ============================================================

CREATE VIEW vw_CaseSummary AS
SELECT
    cc.CaseID,
    cc.ReferenceNo,
    p.FullName AS PatientName,
    p.NIC,
    ct.CaseTypeName,
    s.FullName AS ResponsibleStaff,
    cc.IncidentDate,
    cc.IncidentLocation,
    cc.Status,
    cc.ExaminationDate
FROM ClinicalCase cc
JOIN Patient p ON cc.PatientID = p.PatientID
JOIN CaseType ct ON cc.CaseTypeID = ct.CaseTypeID
JOIN Staff s ON cc.StaffID = s.StaffID;

CREATE VIEW vw_PendingCourtReports AS
SELECT
    mlr.ReportID,
    cc.ReferenceNo,
    p.FullName AS PatientName,
    mlr.CourtName,
    mlr.SerialNo,
    mlr.DateIssued,
    mlr.TrialDate,
    mlr.Status
FROM MedicoLegalReport mlr
JOIN ClinicalCase cc ON mlr.CaseID = cc.CaseID
JOIN Patient p ON cc.PatientID = p.PatientID
WHERE mlr.Status IN ('Draft', 'Issued');

CREATE VIEW vw_EvidenceCustodyTrail AS
SELECT
    e.EvidenceID,
    cc.ReferenceNo,
    e.EvidenceType,
    e.Status AS CurrentStatus,
    coc.TransferDateTime,
    coc.TransferredBy,
    coc.TransferredTo,
    coc.Purpose,
    coc.Remarks
FROM Evidence e
JOIN ClinicalCase cc ON e.CaseID = cc.CaseID
LEFT JOIN ChainOfCustody coc ON e.EvidenceID = coc.EvidenceID;

CREATE VIEW vw_PostmortemSummary AS
SELECT
    pm.PMCaseID,
    pm.InquestNo,
    p.FullName AS DeceasedName,
    p.NIC,
    s.FullName AS Pathologist,
    pm.DateOfInquest,
    pm.TypeOfDeath,
    pm.Status,
    pmr.ExternalFindings,
    pmr.InternalFindings,
    pmr.CauseOfDeath_Ia,
    pmr.CauseOfDeath_Ib,
    pmr.CauseOfDeath_II,
    pmr.MannerOfDeath,
    pmr.Verdict
FROM PostmortemCase pm
JOIN Patient p ON pm.PatientID = p.PatientID
JOIN Staff s ON pm.StaffID = s.StaffID
LEFT JOIN PMRecord pmr ON pm.PMCaseID = pmr.PMCaseID;

CREATE VIEW vw_PendingLabTests AS
SELECT
    lt.TestID,
    cc.ReferenceNo,
    lt.TestType,
    lt.SampleType,
    lt.Laboratory,
    lt.DateRequested
FROM LaboratoryTest lt
JOIN ClinicalCase cc ON lt.CaseID = cc.CaseID
WHERE lt.DateReceived IS NULL;

CREATE VIEW vw_DailyCaseLog AS
SELECT
    DATE(cc.ExaminationDate) AS CaseDate,
    ct.CaseTypeName,
    COUNT(*) AS TotalCases
FROM ClinicalCase cc
JOIN CaseType ct ON cc.CaseTypeID = ct.CaseTypeID
GROUP BY DATE(cc.ExaminationDate), ct.CaseTypeName;

CREATE VIEW vw_StaffCaseWorkload AS
SELECT
    s.StaffID,
    s.FullName,
    s.Role,
    COUNT(cc.CaseID) AS TotalCases
FROM Staff s
LEFT JOIN ClinicalCase cc ON s.StaffID = cc.StaffID
GROUP BY s.StaffID, s.FullName, s.Role;

CREATE VIEW vw_MLEFHistory AS
SELECT
    m.MLEFRecordID,
    m.MLEFNumber,
    cc.ReferenceNo,
    p.FullName AS PatientName,
    e.ExaminationDate,
    m.IssuedDate,
    s.FullName AS IssuedBy,
    m.CategoryOfHurt,
    m.NatureOfHarm
FROM MLEFRecord m
JOIN ClinicalCase cc ON m.CaseID = cc.CaseID
JOIN Patient p ON cc.PatientID = p.PatientID
LEFT JOIN Examination e ON m.ExaminationID = e.ExaminationID
LEFT JOIN Staff s ON m.IssuedBy = s.StaffID;

-- ============================================================
-- STORED PROCEDURES (8 Procedures)
-- ============================================================

-- 1. sp_RegisterPatient: Registers a new patient record
DROP PROCEDURE IF EXISTS sp_RegisterPatient;
DELIMITER //
CREATE PROCEDURE sp_RegisterPatient(
    IN p_FullName VARCHAR(150),
    IN p_NIC VARCHAR(20),
    IN p_Age INT,
    IN p_Gender VARCHAR(10),
    IN p_Address TEXT,
    IN p_ContactNo VARCHAR(20),
    IN p_BHTNo VARCHAR(30),
    IN p_PersonStatus VARCHAR(20)
)
BEGIN
    INSERT INTO Patient (FullName, NIC, Age, Gender, Address, ContactNo, BHTNo, PersonStatus)
    VALUES (p_FullName, p_NIC, p_Age, p_Gender, p_Address, p_ContactNo, p_BHTNo, p_PersonStatus);
    SELECT LAST_INSERT_ID() AS NewPatientID;
END//
DELIMITER ;

-- 2. sp_CreateClinicalCase: Creates a new clinical case file
DROP PROCEDURE IF EXISTS sp_CreateClinicalCase;
DELIMITER //
CREATE PROCEDURE sp_CreateClinicalCase(
    IN p_ReferenceNo VARCHAR(50),
    IN p_PatientID INT,
    IN p_CaseTypeID INT,
    IN p_StaffID INT,
    IN p_PoliceStation VARCHAR(100),
    IN p_IncidentDate DATETIME,
    IN p_ExaminationDate DATETIME
)
BEGIN
    INSERT INTO ClinicalCase (ReferenceNo, PatientID, CaseTypeID, StaffID, PoliceStation, IncidentDate, ExaminationDate, Status)
    VALUES (p_ReferenceNo, p_PatientID, p_CaseTypeID, p_StaffID, p_PoliceStation, p_IncidentDate, p_ExaminationDate, 'Open');
    SELECT LAST_INSERT_ID() AS NewCaseID;
END//
DELIMITER ;

-- 3. sp_RecordExamination: Records clinical examination findings
DROP PROCEDURE IF EXISTS sp_RecordExamination;
DELIMITER //
CREATE PROCEDURE sp_RecordExamination(
    IN p_CaseID INT,
    IN p_StaffID INT,
    IN p_ExaminationDate DATETIME,
    IN p_ExaminationType VARCHAR(50),
    IN p_HistoryText TEXT,
    IN p_InjuriesDescription TEXT
)
BEGIN
    INSERT INTO Examination (CaseID, StaffID, ExaminationDate, ExaminationType, HistoryText, InjuriesDescription)
    VALUES (p_CaseID, p_StaffID, p_ExaminationDate, p_ExaminationType, p_HistoryText, p_InjuriesDescription);
    SELECT LAST_INSERT_ID() AS NewExaminationID;
END//
DELIMITER ;

-- 4. sp_IssueMLEF: Issues a Medico-Legal Examination Form
DROP PROCEDURE IF EXISTS sp_IssueMLEF;
DELIMITER //
CREATE PROCEDURE sp_IssueMLEF(
    IN p_MLEFNumber VARCHAR(50),
    IN p_CaseID INT,
    IN p_ExaminationID INT,
    IN p_IssuedBy INT,
    IN p_CategoryOfHurt VARCHAR(50),
    IN p_NatureOfHarm TEXT
)
BEGIN
    INSERT INTO MLEFRecord (MLEFNumber, CaseID, ExaminationID, IssuedDate, IssuedBy, CategoryOfHurt, NatureOfHarm)
    VALUES (p_MLEFNumber, p_CaseID, p_ExaminationID, NOW(), p_IssuedBy, p_CategoryOfHurt, p_NatureOfHarm);
    SELECT LAST_INSERT_ID() AS NewMLEFRecordID;
END//
DELIMITER ;

-- 5. sp_OrderLabTest: Orders a new laboratory test
DROP PROCEDURE IF EXISTS sp_OrderLabTest;
DELIMITER //
CREATE PROCEDURE sp_OrderLabTest(
    IN p_CaseID INT,
    IN p_TestType VARCHAR(100),
    IN p_SampleType VARCHAR(50),
    IN p_Laboratory VARCHAR(100)
)
BEGIN
    INSERT INTO LaboratoryTest (CaseID, TestType, SampleType, Laboratory, DateRequested)
    VALUES (p_CaseID, p_TestType, p_SampleType, p_Laboratory, NOW());
    SELECT LAST_INSERT_ID() AS NewTestID;
END//
DELIMITER ;

-- 6. sp_LogEvidenceCustody: Logs an evidence item and chain of custody
DROP PROCEDURE IF EXISTS sp_LogEvidenceCustody;
DELIMITER //
CREATE PROCEDURE sp_LogEvidenceCustody(
    IN p_CaseID INT,
    IN p_EvidenceType VARCHAR(100),
    IN p_Description TEXT,
    IN p_StorageLocation VARCHAR(100),
    IN p_CollectedBy INT
)
BEGIN
    INSERT INTO Evidence (CaseID, EvidenceType, Description, DateCollected, StorageLocation, Status)
    VALUES (p_CaseID, p_EvidenceType, p_Description, NOW(), p_StorageLocation, 'InStorage');
    SELECT LAST_INSERT_ID() AS NewEvidenceID;
END//
DELIMITER ;

-- 7. sp_RecordAutopsyResult: Conducts autopsy and updates PMRecord
DROP PROCEDURE IF EXISTS sp_RecordAutopsyResult;
DELIMITER //
CREATE PROCEDURE sp_RecordAutopsyResult(
    IN p_PMCaseID INT,
    IN p_ExternalFindings TEXT,
    IN p_InternalFindings TEXT,
    IN p_CauseOfDeath_Ia VARCHAR(255),
    IN p_CauseOfDeath_Ib VARCHAR(255),
    IN p_MannerOfDeath VARCHAR(50),
    IN p_Verdict VARCHAR(100)
)
BEGIN
    INSERT INTO PMRecord (PMCaseID, ExternalFindings, InternalFindings, CauseOfDeath_Ia, CauseOfDeath_Ib, MannerOfDeath, Verdict)
    VALUES (p_PMCaseID, p_ExternalFindings, p_InternalFindings, p_CauseOfDeath_Ia, p_CauseOfDeath_Ib, p_MannerOfDeath, p_Verdict);
    UPDATE PostmortemCase SET Status = 'Completed' WHERE PMCaseID = p_PMCaseID;
    SELECT LAST_INSERT_ID() AS NewPMRecordID;
END//
DELIMITER ;

-- 8. sp_DispatchCourtReport: Drafts and dispatches medico-legal report
DROP PROCEDURE IF EXISTS sp_DispatchCourtReport;
DELIMITER //
CREATE PROCEDURE sp_DispatchCourtReport(
    IN p_CaseID INT,
    IN p_SerialNo VARCHAR(50),
    IN p_CourtName VARCHAR(150),
    IN p_PreparedBy INT,
    IN p_TrialDate DATE
)
BEGIN
    INSERT INTO MedicoLegalReport (CaseID, SerialNo, CourtName, PreparedBy, TrialDate, Status)
    VALUES (p_CaseID, p_SerialNo, p_CourtName, p_PreparedBy, p_TrialDate, 'Dispatched');
    SELECT LAST_INSERT_ID() AS NewReportID;
END//
DELIMITER ;

-- ============================================================
-- AUDIT TRIGGERS
-- ============================================================

DROP TRIGGER IF EXISTS trg_clinicalcase_insert;
DELIMITER //
CREATE TRIGGER trg_clinicalcase_insert
AFTER INSERT ON ClinicalCase
FOR EACH ROW
BEGIN
    INSERT INTO AuditLog (
        ActionType, Module, TableAffected, RecordID, Details
    )
    VALUES (
        'INSERT',
        'Clinical Case',
        'ClinicalCase',
        NEW.CaseID,
        CONCAT('Clinical case created: ', NEW.ReferenceNo)
    );
END//
DELIMITER ;

DROP TRIGGER IF EXISTS trg_examination_insert;
DELIMITER //
CREATE TRIGGER trg_examination_insert
AFTER INSERT ON Examination
FOR EACH ROW
BEGIN
    INSERT INTO AuditLog (
        ActionType, Module, TableAffected, RecordID, Details
    )
    VALUES (
        'INSERT',
        'Examination',
        'Examination',
        NEW.ExaminationID,
        'New examination record created.'
    );
END//
DELIMITER ;

DROP TRIGGER IF EXISTS trg_mlefrecord_insert;
DELIMITER //
CREATE TRIGGER trg_mlefrecord_insert
AFTER INSERT ON MLEFRecord
FOR EACH ROW
BEGIN
    INSERT INTO AuditLog (
        ActionType, Module, TableAffected, RecordID, Details
    )
    VALUES (
        'INSERT',
        'MLEF',
        'MLEFRecord',
        NEW.MLEFRecordID,
        CONCAT('MLEF record created: ', NEW.MLEFNumber)
    );
END//
DELIMITER ;

DROP TRIGGER IF EXISTS trg_labtest_insert;
DELIMITER //
CREATE TRIGGER trg_labtest_insert
AFTER INSERT ON LaboratoryTest
FOR EACH ROW
BEGIN
    INSERT INTO AuditLog (
        ActionType, Module, TableAffected, RecordID, Details
    )
    VALUES (
        'INSERT',
        'Laboratory',
        'LaboratoryTest',
        NEW.TestID,
        CONCAT('Laboratory test requested: ', NEW.TestType)
    );
END//
DELIMITER ;

DROP TRIGGER IF EXISTS trg_mlr_insert;
DELIMITER //
CREATE TRIGGER trg_mlr_insert
AFTER INSERT ON MedicoLegalReport
FOR EACH ROW
BEGIN
    INSERT INTO AuditLog (
        ActionType, Module, TableAffected, RecordID, Details
    )
    VALUES (
        'INSERT',
        'Medico Legal Report',
        'MedicoLegalReport',
        NEW.ReportID,
        'Medico-legal report created.'
    );
END//
DELIMITER ;

DROP TRIGGER IF EXISTS trg_evidence_insert;
DELIMITER //
CREATE TRIGGER trg_evidence_insert
AFTER INSERT ON Evidence
FOR EACH ROW
BEGIN
    INSERT INTO AuditLog (
        ActionType, Module, TableAffected, RecordID, Details
    )
    VALUES (
        'INSERT',
        'Evidence',
        'Evidence',
        NEW.EvidenceID,
        CONCAT('Evidence added. Type: ', NEW.EvidenceType)
    );
END//
DELIMITER ;

DROP TRIGGER IF EXISTS trg_pmrecord_insert;
DELIMITER //
CREATE TRIGGER trg_pmrecord_insert
AFTER INSERT ON PMRecord
FOR EACH ROW
BEGIN
    INSERT INTO AuditLog (
        ActionType, Module, TableAffected, RecordID, Details
    )
    VALUES (
        'INSERT',
        'Postmortem',
        'PMRecord',
        NEW.PMRecordID,
        'Postmortem report created.'
    );
END//
DELIMITER ;

DROP TRIGGER IF EXISTS trg_document_insert;
DELIMITER //
CREATE TRIGGER trg_document_insert
AFTER INSERT ON Document
FOR EACH ROW
BEGIN
    INSERT INTO AuditLog (
        ActionType, Module, TableAffected, RecordID, Details
    )
    VALUES (
        'INSERT',
        'Document',
        'Document',
        NEW.DocumentID,
        CONCAT('Document uploaded: ', NEW.FileName)
    );
END//
DELIMITER ;

SET FOREIGN_KEY_CHECKS = 1;
