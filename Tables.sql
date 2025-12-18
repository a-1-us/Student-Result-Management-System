CREATE TABLE Departments (
    DepartmentID INT PRIMARY KEY,
    DepartmentName VARCHAR(100) NOT NULL
);


CREATE TABLE Year (
    YearID INT PRIMARY KEY,
    AcademicYear VARCHAR(50) NOT NULL
);


CREATE TABLE Students (
    StudentID INT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    RollNo VARCHAR(20) NOT NULL UNIQUE,
    Email VARCHAR(100),
    DepartmentID INT,
    YearID INT,
    FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID),
    FOREIGN KEY (YearID) REFERENCES Year(YearID)
);


CREATE TABLE Subjects (
    SubjectID INT PRIMARY KEY,
    SubjectName VARCHAR(100) NOT NULL,
    DepartmentID INT,
    FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID)
);


CREATE TABLE Result (
    ResultID INT PRIMARY KEY,
    StudentID INT,
    Name VARCHAR (100),
    YearID INT,
    CGPA DECIMAL(3,2),
    FOREIGN KEY (StudentID) REFERENCES Students(StudentID),
    FOREIGN KEY (YEARID) REFERENCES Year(YearID),
    FOREIGN KEY (Name) REFERENCES Students(Name)
);