"""
Custom CSS styles for the Veterinary CDSS
"""

CUSTOM_CSS = """
<style>
    [data-testid="stSidebar"],
    [data-testid="stSidebarCollapsedControl"] {
        display: none;
    }
    .main-header {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1e3a5f;
        margin-bottom: 0.3rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #4a5568;
        margin-bottom: 1.5rem;
    }
    .urgency-emergency {
        background-color: #c53030;
        color: white;
        padding: 0.4rem 0.8rem;
        border-radius: 6px;
        font-weight: 600;
        display: inline-block;
    }
    .urgency-urgent {
        background-color: #dd6b20;
        color: white;
        padding: 0.4rem 0.8rem;
        border-radius: 6px;
        font-weight: 600;
        display: inline-block;
    }
    .urgency-monitor {
        background-color: #d69e2e;
        color: white;
        padding: 0.4rem 0.8rem;
        border-radius: 6px;
        font-weight: 600;
        display: inline-block;
    }
 .condition-card {
        border-left: 5px solid #121212;
        border: 1px solid #121212;
        padding: 1rem 1.2rem;
        margin-bottom: 1.2rem;
        background-color: white;
        color:#121212;
        border-radius: 0 8px 8px 0;
    }
    .advice-box {
        background-color: white;
        border: 1px solid #121212;
        color: #121212;
        padding: 1rem;
        border-radius: 8px;
        margin-top: 0.5rem;
        margin-bottom: 0.8rem;
    }
    .red-flag {
        color: #c53030;
        font-weight: 500;
    }
</style>
"""
