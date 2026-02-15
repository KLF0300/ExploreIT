
describe('Opret test mission', () => {
  it('Tjekker indhold af Mission Input side', () => {
    cy.visit('http://localhost:3000/index.html')
    cy.checkMissionInputpage()

    const mission = {
        navn: 'Test 1 æøå',
        version: '1.23.34-a',
        explore: 'Hest',
        with: 'test',
        toDiscover: 'opdagelse'
    }
    cy.opretTestMission(mission)
  })
})