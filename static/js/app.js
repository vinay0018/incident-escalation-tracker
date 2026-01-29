document.addEventListener('DOMContentLoaded', () => {
    const incidentForm = document.getElementById('incidentForm');
    const incidentList = document.getElementById('incidentList');
    const statusSelect = document.getElementById('statusSelect');
    const saveStatusBtn = document.getElementById('saveStatusBtn');
    let currentEditSysId = null;

    // Fetch and display incidents
    const fetchIncidents = async () => {
        const response = await fetch('/api/incidents');
        const incidents = await response.json();
        renderIncidents(incidents);
    };

    const renderIncidents = (incidents) => {
        incidentList.innerHTML = '';
        incidents.forEach(incident => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td><strong>${incident.number}</strong></td>
                <td>${incident.short_description}</td>
                <td><span class="priority-${incident.priority}">${incident.priority}</span></td>
                <td>${incident.status}</td>
                <td><span class="escalation-lvl">Level ${incident.escalation_level}</span></td>
                <td>
                    <button onclick="openModal('${incident.sys_id}', '${incident.status}')" class="btn-secondary">Update</button>
                    <button onclick="escalateIncident('${incident.sys_id}')" class="btn-escalate">Escalate</button>
                    <button onclick="deleteIncident('${incident.sys_id}')" class="btn-delete">Delete</button>
                </td>
            `;
            incidentList.appendChild(row);
        });
    };

    // Create Incident
    incidentForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const data = {
            number: document.getElementById('number').value,
            short_description: document.getElementById('short_description').value,
            priority: document.getElementById('priority').value
        };

        const response = await fetch('/api/incidents', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });

        if (response.ok) {
            incidentForm.reset();
            fetchIncidents();
        }
    });

    // Escalate Incident
    window.escalateIncident = async (sys_id) => {
        const response = await fetch(`/api/incidents/${sys_id}/escalate`, { method: 'POST' });
        if (response.ok) {
            fetchIncidents();
        } else {
            const error = await response.json();
            alert(error.error);
        }
    };

    // Delete Incident
    window.deleteIncident = async (sys_id) => {
        if (confirm('Are you sure you want to delete this incident?')) {
            await fetch(`/api/incidents/${sys_id}`, { method: 'DELETE' });
            fetchIncidents();
        }
    };

    // Modal Control
    window.openModal = (sys_id, currentStatus) => {
        currentEditSysId = sys_id;
        statusSelect.value = currentStatus;
        document.getElementById('updateModal').style.display = 'flex';
    };

    window.closeModal = () => {
        document.getElementById('updateModal').style.display = 'none';
    };

    saveStatusBtn.addEventListener('click', async () => {
        const newStatus = statusSelect.value;
        const response = await fetch(`/api/incidents/${currentEditSysId}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ status: newStatus })
        });

        if (response.ok) {
            closeModal();
            fetchIncidents();
        }
    });

    // Initial load
    fetchIncidents();
});
