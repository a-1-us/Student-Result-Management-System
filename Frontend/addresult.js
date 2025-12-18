document.addEventListener('DOMContentLoaded', function() {
    const addStudentForm = document.getElementById('addStudentForm');
    if (addStudentForm) {
        addStudentForm.addEventListener('submit', function(event) {
            event.preventDefault(); // Prevent the default form submission

            const formData = new FormData(addStudentForm);
            const data = {
                StudentID: formData.get('student_id'),
                Name: formData.get('name'),
                RollNo: formData.get('roll_no'),
                Email: formData.get('email'),
                DepartmentID: formData.get('department_id'),
                YearID: formData.get('year_id')
            };

            console.log('Data being sent:', data); // Debugging log

            fetch('/students', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            })
            .then(response => {
                console.log('Response status:', response.status); // Log response status
                return response.json();
            })
            .then(data => {
                console.log('Success:', data);
                document.getElementById('successMessage').innerText = 'Student added successfully!'; // Show success message
            })
            .catch((error) => {
                console.error('Error:', error);
                document.getElementById('successMessage').innerText = 'Error adding student.'; // Show error message
            });
        });
    }
});
