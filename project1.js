// ============================
// FRONTEND - REACT
// ============================

// ============================
// src/index.js
// ============================

import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import "./App.css";

const root = ReactDOM.createRoot(document.getElementById("root"));

root.render( <
    React.StrictMode >
    <
    App / >
    <
    /React.StrictMode>
);


// ============================
// src/App.js
// ============================

import React from "react";
import Projects from "./Projects";
import Contact from "./Contact";

function App() {
    return ( <
        div >
        <
        nav className = "navbar" >
        <
        h1 > My Portfolio < /h1>

        <
        ul >
        <
        li > < a href = "#home" > Home < /a></li >
        <
        li > < a href = "#skills" > Skills < /a></li >
        <
        li > < a href = "#projects" > Projects < /a></li >
        <
        li > < a href = "#contact" > Contact < /a></li >
        <
        /ul> < /
        nav >

        <
        section id = "home"
        className = "hero" >
        <
        h2 > Hello, I 'm Yaswanth</h2> <
        p > Aspiring Data Analyst & Full Stack Developer < /p> < /
        section >

        <
        section id = "skills"
        className = "skills" >
        <
        h2 > Skills < /h2>

        <
        div className = "skill-box" >
        <
        p > Python < /p> <
        p > SQL < /p> <
        p > Power BI < /p> <
        p > React.js < /p> <
        p > Node.js < /p> <
        p > MongoDB < /p> < /
        div > <
        /section>

        <
        Projects / >

        <
        Contact / >
        <
        /div>
    );
}

export default App;


// ============================
// src/Projects.js
// ============================

import React, { useEffect, useState } from "react";
import axios from "axios";

function Projects() {
    const [projects, setProjects] = useState([]);

    useEffect(() => {
        axios
            .get("http://localhost:5000/projects")
            .then((res) => setProjects(res.data))
            .catch((err) => console.log(err));
    }, []);

    return ( <
        section id = "projects"
        className = "projects" >
        <
        h2 > Projects < /h2>

        <
        div className = "project-container" > {
            projects.map((project) => ( <
                div className = "project-card"
                key = { project._id } >
                <
                h3 > { project.title } < /h3>

                <
                p > { project.description } < /p>

                <
                p >
                <
                strong > Tech: < /strong>{" "} { project.technologies.join(", ") } < /
                p >

                <
                a href = { project.githubLink } > GitHub < /a> < /
                div >
            ))
        } <
        /div> < /
        section >
    );
}

export default Projects;


// ============================
// src/Contact.js
// ============================

import React, { useState } from "react";
import axios from "axios";

function Contact() {
    const [form, setForm] = useState({
        name: "",
        email: "",
        message: "",
    });

    const handleChange = (e) => {
        setForm({
            ...form,
            [e.target.name]: e.target.value,
        });
    };

    const handleSubmit = async(e) => {
        e.preventDefault();

        await axios.post("http://localhost:5000/contact", form);

        alert("Message Sent");

        setForm({
            name: "",
            email: "",
            message: "",
        });
    };

    return ( <
        section id = "contact"
        className = "contact" >
        <
        h2 > Contact Me < /h2>

        <
        form onSubmit = { handleSubmit } >
        <
        input type = "text"
        name = "name"
        placeholder = "Your Name"
        value = { form.name }
        onChange = { handleChange }
        />

        <
        input type = "email"
        name = "email"
        placeholder = "Your Email"
        value = { form.email }
        onChange = { handleChange }
        />

        <
        textarea name = "message"
        placeholder = "Your Message"
        value = { form.message }
        onChange = { handleChange }
        />

        <
        button type = "submit" > Send < /button> < /
        form > <
        /section>
    );
}

export default Contact;


// ============================
// src/App.css
// ============================

body {
    margin: 0;
    font - family: Arial;
    background: #111;



  color: white;



}







.navbar {



  display: flex;



  justify-content: space-between;



  padding: 20px;



  background: black;



}







.navbar ul {



  display: flex;



  list-style: none;



  gap: 20px;



}







.navbar a {



  color: white;



  text-decoration: none;



}







.hero {



  text-align: center;



  padding: 100px 20px;



}







.skills {



  padding: 50px;



  text-align: center;



}







.skill-box {



  display: flex;



  justify-content: center;



  gap: 20px;



  flex-wrap: wrap;



}







.skill-box p {



  background: # 222;
    padding: 10 px 20 px;
    border - radius: 10 px;
}

.projects {
    padding: 50 px;
    text - align: center;
}

.project - container {
    display: flex;
    gap: 20 px;
    flex - wrap: wrap;
    justify - content: center;
}

.project - card {
        background: #222;



  padding: 20px;



  border-radius: 10px;



  width: 300px;



}







.contact {



  padding: 50px;



  text-align: center;



}







.contact form {



  display: flex;



  flex-direction: column;



  width: 300px;



  margin: auto;



  gap: 10px;



}







.contact input,



.contact textarea {



  padding: 10px;



}







.contact button {



  padding: 10px;



  background: cyan;



  border: none;



  cursor: pointer;



}











// = === === === === === === === === ===
            // BACKEND - NODE + EXPRESS
            // ============================


            // ============================
            // server/server.js
            // ============================

            const express = require("express");
        const mongoose = require("mongoose");
        const cors = require("cors");

        const app = express();

        app.use(cors());
        app.use(express.json());

        mongoose.connect(
            "mongodb://127.0.0.1:27017/portfolioDB"
        )
        .then(() => console.log("MongoDB Connected"))
        .catch((err) => console.log(err));

        const Project = require("./Project");
        const Contact = require("./Contact");

        app.get("/", (req, res) => {
            res.send("Portfolio API Running");
        });

        app.get("/projects", async(req, res) => {
            const projects = await Project.find();

            res.json(projects);
        });

        app.post("/contact", async(req, res) => {
            const contact = new Contact(req.body);

            await contact.save();

            res.json({
                message: "Contact Saved",
            });
        });

        app.listen(5000, () => {
            console.log("Server running on port 5000");
        });


        // ============================
        // server/Project.js
        // ============================

        const mongoose = require("mongoose");

        const projectSchema = new mongoose.Schema({
            title: String,
            description: String,
            technologies: [String],
            githubLink: String,
        });

        module.exports = mongoose.model(
            "Project",
            projectSchema
        );


        // ============================
        // server/Contact.js
        // ============================

        const mongoose = require("mongoose");

        const contactSchema = new mongoose.Schema({
            name: String,
            email: String,
            message: String,
        });

        module.exports = mongoose.model(
            "Contact",
            contactSchema
        );


        // ============================
        // PACKAGE INSTALL COMMANDS
        // ============================

        // FRONTEND

        npm install axios react - router - dom react - icons

        // BACKEND

        npm install express mongoose cors dotenv nodemon


        // ============================
        // RUN COMMANDS
        // ============================

        // START BACKEND

        node server.js

        // START FRONTEND

        npm start