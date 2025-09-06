# create-form-method2
Creating a form in Django has four simple steps:  1. forms.py – Define the form fields.   2. views.py – Handle and validate the submitted data.   3. models.py – Create a database table to store the data.   4. form.html – Build the template to display the form.    This keeps the process clear: form → view → model → template.
Django Form Creation

This project demonstrates how to create and handle a form in Django using four steps.

Steps

1. Creating Forms page (pages/forms.py)

Define the Django form class and its fields.



2. Receiving the Form data (pages/views.py)

Handle the form submission.

Validate the input.

Save the data or return errors if validation fails.



3. Creating a Table in the Database (pages/models.py)

Define a model that represents the form fields.

Run migrations to create the database table.



4. Creating a Template for the Form (templates/pages/form.html)

Build the HTML page that displays the form.

Include Django template tags for rendering the form and CSRF protection.




Summary

The workflow consists of:

1. Designing the form class.


2. Handling submissions in views.


3. Storing data in the database model.


4. Displaying the form using a template.



This ensures a complete cycle from user input to database storage in Django.
