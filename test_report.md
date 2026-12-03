
# Drone Security Analyst - Test Report

## Test Case 1: Truck Detection
Input: Blue truck entered the gate.
Expected Result: Truck should be identified.
Status: Tested manually.

## Test Case 2: Person Detection
Input: Two people walking.
Expected Result: Person should be identified.
Status: Tested manually.

## Test Case 3: Midnight Alert
Input: Person standing near the gate at 00:01.
Expected Result: Midnight security alert should be generated.
Status: Tested manually.

## Test Case 4: Search Functionality
Input: Search for truck.
Expected Result: Matching truck events should appear.
Status: Tested manually.

## Test Case 5: Database Storage
Input: Process simulated drone frames.
Expected Result: Events should be stored in SQLite.
Status: Tested manually.

## Limitations
The current prototype uses simulated frame descriptions and text-based rules. Real video detection and Vision-Language Model integration are future improvements.
