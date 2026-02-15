// ***********************************************
// This example commands.js shows you how to
// create various custom commands and overwrite
// existing commands.
//
// For more comprehensive examples of custom
// commands please read more here:
// https://on.cypress.io/custom-commands
// ***********************************************
//
//
// -- This is a parent command --
// Cypress.Commands.add('login', (email, password) => { ... })
//
//
// -- This is a child command --
// Cypress.Commands.add('drag', { prevSubject: 'element'}, (subject, options) => { ... })
//
//
// -- This is a dual command --
// Cypress.Commands.add('dismiss', { prevSubject: 'optional'}, (subject, options) => { ... })
//
//
// -- This will overwrite an existing command --
// Cypress.Commands.overwrite('visit', (originalFn, url, options) => { ... })

Cypress.Commands.add('checkMissionInputpage', () => {
  cy.contains('Mission Input').should('exist')
  cy.contains('System under test').should('exist')
  cy.contains('Name:').should('exist')
  cy.contains('Version:').should('exist')
  cy.contains('Mission').should('exist')
  cy.contains('Explore:').should('exist')
  cy.contains('With:').should('exist')
  cy.contains('To discover').should('exist')
  cy.contains('Submit').should('exist')
})

Cypress.Commands.add('opretTestMission', (mission) => {
  cy.contains('Name:').type(mission.navn)
  cy.contains('Version:').type(mission.version)
  cy.contains('Explore:').type(mission.explore)
  cy.contains('With:').type(mission.with)
  cy.contains('To discover').type(mission.toDiscover)
  cy.contains('Submit').click()
})

